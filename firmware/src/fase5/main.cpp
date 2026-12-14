// Fase 5: presencia, nivel de tolva y hora.
// - Escanea el bus I2C (deben aparecer 0x29, 0x30 y 0x68).
// - Avisa cuando llega y se va el gato.
// - El lector RFID solo se escucha mientras hay presencia.
// Comandos por consola (escribe y pulsa Enter):
//   p                    recalibrar la referencia de presencia (sin nadie delante)
//   n l / n v            guardar el nivel de tolva llena / vacía
//   h 2026-12-05 18:30:00  poner en hora el reloj (DS1307 o DS3231)
//   v                    ver distancias crudas durante 10 s
#include <Arduino.h>
#include "reloj.h"
#include "pines.h"
#include "interfaz.h"
#include "sensores.h"
#include "rdm6300.h"
#include "chapitas.h"

Reloj rtc;
bool hayRtc = false;
sensores::Presencia presencia;
sensores::NivelTolva tolva;
Rdm6300 lector(Serial2);
Chapitas chapitas;

String ahoraTxt() {
  if (!hayRtc) return String(millis() / 1000) + " s";
  DateTime t = rtc.now();
  char b[20];
  snprintf(b, sizeof(b), "%04d-%02d-%02d %02d:%02d:%02d", t.year(), t.month(), t.day(), t.hour(), t.minute(), t.second());
  return String(b);
}

String linea;
uint32_t verHasta = 0;

void comando(const String& l) {
  if (l == "p") { presencia.calibrar(); Serial.printf("Referencia de presencia: %d mm\n", presencia.base()); }
  else if (l == "n l") { tolva.calibrarLlena(); Serial.printf("Tolva llena: %d mm\n", tolva.llenaMm()); }
  else if (l == "n v") { tolva.calibrarVacia(); Serial.printf("Tolva vacía: %d mm\n", tolva.vaciaMm()); }
  else if (l.startsWith("h ")) {
    int a, m, d, hh, mm, ss;
    if (hayRtc && sscanf(l.c_str() + 2, "%d-%d-%d %d:%d:%d", &a, &m, &d, &hh, &mm, &ss) == 6) {
      rtc.adjust(DateTime(a, m, d, hh, mm, ss));
      Serial.println("Hora guardada: " + ahoraTxt());
    } else Serial.println("Uso: h 2026-12-05 18:30:00  (necesita el reloj)");
  } else if (l == "v") verHasta = millis() + 10000;
  else if (l.length()) Serial.println("Comandos: p | n l | n v | h AAAA-MM-DD hh:mm:ss | v");
}

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println("== Fase 5: presencia, nivel y hora ==");
  interfaz::begin();
  chapitas.begin();
  lector.begin(PIN_RF_RX);

  int ok = sensores::begin();
  sensores::escanearI2C(Serial);
  Serial.printf("ToF presencia: %s   ToF nivel: %s\n", ok & 1 ? "OK" : "FALLA", ok & 2 ? "OK" : "FALLA");

  hayRtc = rtc.begin();
  if (!hayRtc) Serial.printf("%s no encontrado (es opcional).\n", NOMBRE_RELOJ);
  else if (rtc.lostPower()) Serial.printf("El %s perdió la hora: ponla con  h AAAA-MM-DD hh:mm:ss\n", NOMBRE_RELOJ);
  Serial.println("Hora: " + ahoraTxt());

  tolva.begin();
  Serial.println("Calibrando la referencia de presencia: no te pongas delante 2 s...");
  delay(2000);
  presencia.calibrar();
  Serial.printf("Referencia de presencia: %d mm. Se cuenta presencia por debajo de %d mm.\n", presencia.base(), presencia.base() - presencia.margenMm);
}

bool estabaPresente = false;
uint32_t llegada = 0, ultimoInforme = 0;

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { linea.trim(); comando(linea); linea = ""; }
    else linea += c;
  }

  bool presente = presencia.actualizar();
  if (presente && !estabaPresente) {
    llegada = millis();
    Serial.println("[" + ahoraTxt() + "] LLEGA el gato");
    interfaz::color(interfaz::AZUL);
    lector.descartar();  // empieza a escuchar el lector desde cero
  }
  if (!presente && estabaPresente) {
    Serial.printf("[%s] SE VA el gato (estuvo %lu s)\n", ahoraTxt().c_str(), (unsigned long)((millis() - llegada) / 1000));
    interfaz::color(interfaz::APAGADO);
  }
  estabaPresente = presente;

  // El lector solo cuenta con presencia; si no, se descartan sus datos.
  uint64_t tag;
  if (presente) {
    if (lector.leer(tag)) {
      bool aut = chapitas.autorizada(tag);
      Serial.printf("[%s] chapita %s %s\n", ahoraTxt().c_str(), Rdm6300::aTexto(tag).c_str(), aut ? "AUTORIZADA" : "no autorizada");
      interfaz::color(aut ? interfaz::VERDE : interfaz::ROJO);
    }
  } else {
    lector.descartar();
  }

  if (verHasta && millis() < verHasta) {
    Serial.printf("presencia %4d mm   nivel %4d mm\n", presencia.ultima(), sensores::leerMm(sensores::tofNivel));
    delay(200);
  }

  if (millis() - ultimoInforme > 30000) {
    ultimoInforme = millis();
    int pct = tolva.porcentaje();
    Serial.printf("[%s] tolva: %s\n", ahoraTxt().c_str(), pct < 0 ? "sin lectura" : (String(pct) + " %").c_str());
  }
}
