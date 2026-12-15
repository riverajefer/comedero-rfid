// Prueba aislada del reloj DS1307 (módulo "Tiny RTC" o similar), I2C en 0x68.
// Solo necesita el ESP32 y el reloj. Puede compartir el bus con los VL53L0X.
//
// Conexión (protoboard):
//   DS1307 VCC -> 5V (el DS1307 necesita 4,5–5,5 V; a 3,3 V no responde)
//   DS1307 GND -> GND
//   DS1307 SDA -> GPIO21      DS1307 SCL -> GPIO22
//   Pila en el módulo (LIR2032, o CR2032 si se quitó el circuito de carga).
//   OJO: si el módulo trae pull-up a 5 V en SDA/SCL, quítalas: el ESP32 solo aguanta 3,3 V.
//
// Monitor serie a 115200 baudios. Escribe el comando y pulsa Enter:
//   h 2026-12-14 18:30:00   poner en hora
//   c                       poner la hora en que se compiló el programa
//   s                       escanear el bus I2C
#include <Arduino.h>
#include <Wire.h>
#include <RTClib.h>

constexpr int PIN_SDA = 21;   // mismos pines que el comedero (pines.h)
constexpr int PIN_SCL = 22;

RTC_DS1307 rtc;
bool hayRtc = false;
String linea;

void escanearI2C() {
  Serial.print("I2C:");
  int n = 0;
  for (uint8_t a = 1; a < 127; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) { Serial.printf(" 0x%02X", a); n++; }
  }
  Serial.println(n ? "" : " ningún dispositivo");
}

String texto(const DateTime& t) {
  char b[20];
  snprintf(b, sizeof(b), "%04d-%02d-%02d %02d:%02d:%02d", t.year(), t.month(), t.day(), t.hour(), t.minute(), t.second());
  return String(b);
}

void comando(String l) {
  l.trim();
  if (l == "s") { escanearI2C(); return; }
  if (!hayRtc) { if (l.length()) Serial.println("El reloj no responde: revisa la conexión y reinicia."); return; }
  if (l.startsWith("h ")) {
    int a, m, d, hh, mm, ss;
    if (sscanf(l.c_str() + 2, "%d-%d-%d %d:%d:%d", &a, &m, &d, &hh, &mm, &ss) == 6) {
      rtc.adjust(DateTime(a, m, d, hh, mm, ss));
      Serial.println("Hora guardada: " + texto(rtc.now()));
    } else Serial.println("Uso: h 2026-12-14 18:30:00");
  } else if (l == "c") {
    rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));
    Serial.println("Hora de compilación guardada: " + texto(rtc.now()));
  } else if (l.length()) Serial.println("Comandos: h AAAA-MM-DD hh:mm:ss | c | s");
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("== Prueba del reloj DS1307 ==");
  Wire.begin(PIN_SDA, PIN_SCL);
  escanearI2C();   // debe salir 0x68 (y 0x50 si el módulo trae memoria EEPROM)

  hayRtc = rtc.begin();
  if (!hayRtc) {
    Serial.println("ERROR: el DS1307 no responde en 0x68.");
    Serial.println("  Revisa VCC a 5 V (a 3,3 V no funciona), GND, SDA (GPIO21), SCL (GPIO22) y que la pila esté puesta.");
  } else if (!rtc.isrunning()) {
    Serial.println("El reloj está parado (pila nueva o sin pila). Ponlo en hora con: h 2026-12-14 18:30:00  (o c)");
  } else {
    Serial.println("Reloj OK y en marcha.");
  }
  Serial.println("Comandos: h AAAA-MM-DD hh:mm:ss = poner en hora | c = hora de compilación | s = escanear I2C");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { if (linea.length()) comando(linea); linea = ""; }
    else linea += c;
  }
  static uint32_t ultimo = 0;
  if (hayRtc && millis() - ultimo >= 1000) {
    ultimo = millis();
    Serial.printf("%s%s\n", texto(rtc.now()).c_str(), rtc.isrunning() ? "" : "  (parado)");
  }
}
