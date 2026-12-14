// Prueba de los dos VL53L0X juntos: presencia (0x30) y nivel del depósito (0x29).
// Los dos salen de fábrica en 0x29: se encienden de uno en uno con XSHUT
// y al de presencia se le cambia la dirección a 0x30, igual que en el comedero.
//
// Conexión (protoboard), los dos sensores comparten VIN, GND, SDA y SCL:
//   VIN -> 3V3   GND -> GND   SDA -> GPIO21   SCL -> GPIO22
//   XSHUT del sensor de PRESENCIA -> GPIO18
//   XSHUT del sensor de NIVEL     -> GPIO19
//   Sin resistencias pull-up externas: los GY-530 ya traen las suyas.
//
// Monitor serie a 115200 baudios. Escribe el comando y pulsa Enter:
//   v   mostrar u ocultar las distancias cada 0,3 s
//   s   escanear el bus I2C
#include <Arduino.h>
#include <Wire.h>
#include <VL53L0X.h>

constexpr int PIN_SDA    = 21;   // mismos pines que el comedero (pines.h)
constexpr int PIN_SCL    = 22;
constexpr int PIN_XSHUT1 = 18;   // presencia
constexpr int PIN_XSHUT2 = 19;   // nivel

VL53L0X tofPresencia;  // queda en 0x30
VL53L0X tofNivel;      // queda en 0x29
bool okPresencia = false, okNivel = false;
bool verDistancia = true;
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

int leerMm(VL53L0X& s) {
  uint16_t d = s.readRangeContinuousMillimeters();
  if (s.timeoutOccurred() || d >= 2000) return -1;
  return d;
}

void imprimir(const char* nombre, bool ok, int d) {
  if (!ok) Serial.printf("%s: ---      ", nombre);
  else if (d < 0) Serial.printf("%s: fuera    ", nombre);
  else Serial.printf("%s: %4d mm  ", nombre, d);
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("== Prueba de los dos VL53L0X (presencia + nivel) ==");
  Wire.begin(PIN_SDA, PIN_SCL);

  // 1. Los dos apagados.
  pinMode(PIN_XSHUT1, OUTPUT);
  pinMode(PIN_XSHUT2, OUTPUT);
  digitalWrite(PIN_XSHUT1, LOW);
  digitalWrite(PIN_XSHUT2, LOW);
  delay(10);
  Serial.print("Los dos apagados       -> "); escanearI2C();   // no debe salir nada

  // 2. Encender presencia y cambiarlo a 0x30.
  digitalWrite(PIN_XSHUT1, HIGH);
  delay(10);
  tofPresencia.setTimeout(100);
  if (tofPresencia.init()) {
    tofPresencia.setAddress(0x30);
    tofPresencia.startContinuous(0);
    okPresencia = true;
  }
  Serial.print("Solo presencia         -> "); escanearI2C();   // debe salir 0x30

  // 3. Encender nivel, que se queda en 0x29.
  digitalWrite(PIN_XSHUT2, HIGH);
  delay(10);
  tofNivel.setTimeout(100);
  if (tofNivel.init()) {
    tofNivel.startContinuous(0);
    okNivel = true;
  }
  Serial.print("Presencia + nivel      -> "); escanearI2C();   // debe salir 0x29 0x30

  Serial.printf("Presencia (0x30): %s   Nivel (0x29): %s\n", okPresencia ? "OK" : "FALLA", okNivel ? "OK" : "FALLA");
  if (!okPresencia) Serial.println("  Presencia falla: revisa su XSHUT en GPIO18 y sus cables VIN/GND/SDA/SCL.");
  if (!okNivel)     Serial.println("  Nivel falla: revisa su XSHUT en GPIO19 y sus cables VIN/GND/SDA/SCL.");
  Serial.println("Comandos: v = distancias on/off | s = escanear I2C");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') {
      linea.trim();
      if (linea == "v") { verDistancia = !verDistancia; Serial.printf("Distancias: %s\n", verDistancia ? "ON" : "OFF"); }
      else if (linea == "s") escanearI2C();
      else if (linea.length()) Serial.println("Comandos: v | s");
      linea = "";
    } else linea += c;
  }

  static uint32_t ultimo = 0;
  if (verDistancia && millis() - ultimo >= 300) {
    ultimo = millis();
    imprimir("Presencia", okPresencia, okPresencia ? leerMm(tofPresencia) : -1);
    imprimir("Nivel", okNivel, okNivel ? leerMm(tofNivel) : -1);
    Serial.println();
  }
}
