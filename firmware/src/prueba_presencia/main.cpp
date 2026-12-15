// Prueba aislada del sensor de presencia VL53L0X (ToF, I2C).
// Solo necesita el ESP32 y un VL53L0X: sin RFID, báscula, motor ni tapa.
// Igual que en el comedero, el sensor de presencia queda en la dirección 0x30.
//
// Conexión (protoboard):
//   VL53L0X VIN   -> 3V3 del ESP32     VL53L0X GND -> GND
//   VL53L0X SDA   -> GPIO21            VL53L0X SCL -> GPIO22
//   VL53L0X XSHUT -> GPIO18
//   (El módulo GY-530 ya trae resistencias pull-up; las 4,7k externas son opcionales aquí.)
//
// Monitor serie a 115200 baudios. Escribe el comando y pulsa Enter:
//   p   medir la referencia (sin nada delante del sensor)
//   v   mostrar u ocultar la distancia cada 0,2 s
//   s   escanear el bus I2C
#include <Arduino.h>
#include <Wire.h>
#include <VL53L0X.h>

constexpr int PIN_SDA    = 21;   // mismos pines que el comedero (pines.h)
constexpr int PIN_SCL    = 22;
constexpr int PIN_XSHUT1 = 18;
constexpr uint8_t DIR_PRESENCIA = 0x30;

constexpr int MARGEN_MM = 60;    // cuánto más cerca que la referencia cuenta como "algo delante"
constexpr int MAX_MM    = 400;   // la referencia nunca pasa de aquí

VL53L0X tof;
bool sensorOk = false;
bool verDistancia = true;
int referencia = MAX_MM;
bool presente = false;
int seguidas = 0;
uint32_t vistoMs = 0;
String linea;

void escanearI2C() {
  Serial.print("I2C:");
  int n = 0;
  for (uint8_t a = 1; a < 127; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) { Serial.printf(" 0x%02X", a); n++; }
  }
  Serial.println(n ? "" : " ningún dispositivo (revisa VIN, GND, SDA y SCL)");
}

// Lectura en mm, o -1 si no hay medida (fuera de rango o error).
int leerMm() {
  uint16_t d = tof.readRangeContinuousMillimeters();
  if (tof.timeoutOccurred() || d >= 2000) return -1;
  return d;
}

void calibrar() {
  long suma = 0; int n = 0;
  for (int i = 0; i < 20; i++) { int d = leerMm(); if (d > 0) { suma += d; n++; } }
  referencia = n ? min((int)(suma / n), MAX_MM) : MAX_MM;
  Serial.printf("Referencia: %d mm (detecta algo a menos de %d mm)\n", referencia, referencia - MARGEN_MM);
}

void comando(String l) {
  l.trim();
  if (l == "p") { if (sensorOk) calibrar(); }
  else if (l == "v") { verDistancia = !verDistancia; Serial.printf("Distancia continua: %s\n", verDistancia ? "ON" : "OFF"); }
  else if (l == "s") escanearI2C();
  else if (l.length()) Serial.println("Comandos: p | v | s");
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("== Prueba del sensor de presencia VL53L0X ==");
  Wire.begin(PIN_SDA, PIN_SCL);

  // Apagar y encender por XSHUT: el sensor vuelve a 0x29 aunque el ESP32 se haya reiniciado sin cortar la corriente.
  pinMode(PIN_XSHUT1, OUTPUT);
  digitalWrite(PIN_XSHUT1, LOW);
  delay(10);
  digitalWrite(PIN_XSHUT1, HIGH);
  delay(10);

  Serial.print("Antes del cambio de dirección -> ");
  escanearI2C();  // debe salir 0x29

  tof.setTimeout(100);
  if (tof.init()) {
    tof.setAddress(DIR_PRESENCIA);
    tof.startContinuous(0);
    sensorOk = true;
    Serial.print("Después del cambio de dirección -> ");
    escanearI2C();  // debe salir 0x30
    Serial.printf("VL53L0X OK en 0x%02X\n", tof.getAddress());
    calibrar();
  } else {
    Serial.println("ERROR: el VL53L0X no responde en 0x29.");
    Serial.println("  Si arriba salió 0x30, XSHUT no está en GPIO18: desconecta y conecta el USB.");
    Serial.println("  Si no salió nada, revisa VIN, GND, SDA (GPIO21) y SCL (GPIO22).");
  }
  Serial.println("Comandos: p = referencia | v = distancia on/off | s = escanear I2C");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { if (linea.length()) comando(linea); linea = ""; }
    else linea += c;
  }
  if (!sensorOk) return;

  int d = leerMm();
  bool cerca = d > 0 && d < referencia - MARGEN_MM;
  seguidas = cerca ? seguidas + 1 : 0;
  if (seguidas >= 3) {
    vistoMs = millis();
    if (!presente) { presente = true; Serial.printf(">>> PRESENCIA a %d mm\n", d); }
  }
  if (presente && millis() - vistoMs > 2000) { presente = false; Serial.println("<<< Ya no hay nada delante"); }

  static uint32_t ultimo = 0;
  if (verDistancia && millis() - ultimo >= 200) {
    ultimo = millis();
    if (d < 0) Serial.println("Distancia: fuera de rango");
    else Serial.printf("Distancia: %4d mm %s\n", d, presente ? "(presencia)" : "");
  }
}
