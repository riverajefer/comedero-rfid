// Fase 7, paso 1: prueba de la tapa sola.
// Comandos por consola (escribe y pulsa Enter):
//   a        abrir
//   c        cerrar (vuelve a abrir si el sensor de presencia detecta algo)
//   x 50     hacer 50 ciclos de abrir y cerrar
//   s        invertir el sentido del motor
//   f        ver el estado de los finales de carrera
#include <Arduino.h>
#include "pines.h"
#include "interfaz.h"
#include "sensores.h"
#include "tapa.h"

sensores::Presencia presencia;
bool hayToF = false;
String linea;

bool hayObstaculo() {
  if (!hayToF) return false;
  presencia.actualizar();
  return presencia.detectadoAhora();
}

void estado() {
  Serial.printf("Final ABIERTA (GPIO%d): %s   Final CERRADA (GPIO%d): %s\n",
                PIN_LID_OPEN, tapa::abierta() ? "pulsado" : "libre",
                PIN_LID_CLOSED, tapa::cerrada() ? "pulsado" : "libre");
}

tapa::Resultado cerrarSeguro() {
  auto r = tapa::cerrar(hayObstaculo);
  if (r == tapa::Resultado::OBSTACULO) {
    Serial.println("Obstáculo al cerrar: vuelvo a abrir.");
    interfaz::pitido(100, 2);
    tapa::abrir();
  }
  return r;
}

void ciclos(int n) {
  if (n <= 0) n = 50;
  int fallos = 0;
  for (int i = 1; i <= n; i++) {
    uint32_t t0 = millis();
    auto ra = tapa::abrir();
    uint32_t ta = millis() - t0;
    delay(500);
    t0 = millis();
    auto rc = tapa::cerrar();
    uint32_t tc = millis() - t0;
    bool ok = ra == tapa::Resultado::OK && rc == tapa::Resultado::OK;
    if (!ok) fallos++;
    Serial.printf("Ciclo %2d: abrir %s (%.1f s), cerrar %s (%.1f s)\n", i,
                  tapa::texto(ra), ta / 1000.0, tapa::texto(rc), tc / 1000.0);
    delay(500);
    if (Serial.available()) { Serial.println("Interrumpido."); break; }
  }
  Serial.printf("Fallos: %d de %d\n", fallos, n);
}

void comando(const String& l) {
  if (l == "a") { uint32_t t = millis(); auto r = tapa::abrir(); Serial.printf("Abrir: %s en %.1f s\n", tapa::texto(r), (millis() - t) / 1000.0); }
  else if (l == "c") { uint32_t t = millis(); auto r = cerrarSeguro(); Serial.printf("Cerrar: %s en %.1f s\n", tapa::texto(r), (millis() - t) / 1000.0); }
  else if (l.startsWith("x")) ciclos(l.substring(1).toInt());
  else if (l == "s") { tapa::invertirSentido(); Serial.println("Sentido invertido y guardado."); }
  else if (l == "f") estado();
  else if (l.length()) Serial.println("Comandos: a | c | x <n> | s | f");
}

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println("== Fase 7: prueba de la tapa ==");
  interfaz::begin();
  tapa::begin();
  hayToF = sensores::begin() & 1;
  if (hayToF) { delay(500); presencia.calibrar(); Serial.printf("Referencia de presencia: %d mm\n", presencia.base()); }
  else Serial.println("Sin sensor de presencia: el cierre no podrá detectar obstáculos.");
  estado();
  Serial.println("Comandos: a | c | x <n> | s | f");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { linea.trim(); comando(linea); linea = ""; }
    else linea += c;
  }
}
