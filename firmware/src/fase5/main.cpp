// Fase 5: dispensado con el sinfín.
// Comandos por consola (escribe y pulsa Enter):
//   v 10     girar 10 vueltas y medir los gramos por vuelta
//   d 20     dispensar 20 g
//   s        invertir el sentido de giro (si el sinfín empuja hacia atrás)
//   r        prueba de ruido: motor girando 10 s mientras se lee la chapita
//   t        tara
// Botones: RACIÓN = 20 g, SET = tara.
#include <Arduino.h>
#include <Preferences.h>
#include "pines.h"
#include "boton.h"
#include "interfaz.h"
#include "bascula.h"
#include "sinfin.h"
#include "dispensador.h"
#include "rdm6300.h"

constexpr float RACION_BOTON = 20;

Boton btnFeed(PIN_BTN_FEED), btnSet(PIN_BTN_SET);
Rdm6300 lector(Serial2);
Preferences prefs;
String linea;

void medirVueltas(float n) {
  if (n <= 0) n = 10;
  float g0 = bascula::gramos(10);
  Serial.printf("Girando %.1f vueltas...\n", n);
  sinfin::activar(true);
  sinfin::girar(n);
  sinfin::activar(false);
  delay(800);
  float g = bascula::gramos(10) - g0;
  Serial.printf("Cayeron %.1f g -> %.2f g por vuelta\n", g, g / n);
  prefs.putFloat("gxv", g / n);
}

void dispensar(float g) {
  if (g <= 0) { Serial.println("Uso: d 20"); return; }
  Serial.printf("Dispensando %.1f g\n", g);
  interfaz::color(interfaz::AZUL);
  auto inf = dispensador::dispensar(g, &Serial);
  Serial.printf("Resultado: %s. Servido %.1f g (pedido %.1f) en %.1f vueltas y %.1f s\n",
                dispensador::texto(inf.resultado), inf.gramos, g, inf.vueltas, inf.ms / 1000.0);
  if (inf.resultado == dispensador::Resultado::OK) { interfaz::color(interfaz::VERDE); interfaz::pitido(60); }
  else { interfaz::color(interfaz::ROJO); interfaz::pitido(300, 3); }
}

void pruebaRuido() {
  Serial.println("Motor girando 10 s. Acerca la chapita poco a poco y anota a qué distancia la lee.");
  sinfin::activar(true);
  uint32_t fin = millis() + 10000;
  int lecturas = 0;
  while (millis() < fin) {
    sinfin::girar(0.125f);
    uint64_t tag;
    if (lector.leer(tag, 300)) { lecturas++; Serial.printf("  leída %s\n", Rdm6300::aTexto(tag).c_str()); }
  }
  sinfin::activar(false);
  Serial.printf("Fin de la prueba: %d lecturas con el motor en marcha.\n", lecturas);
}

void comando(const String& l) {
  if (l.startsWith("v")) medirVueltas(l.substring(1).toFloat());
  else if (l.startsWith("d")) dispensar(l.substring(1).toFloat());
  else if (l == "s") {
    sinfin::sentidoNormal = !sinfin::sentidoNormal;
    prefs.putBool("sentido", sinfin::sentidoNormal);
    Serial.println("Sentido invertido y guardado.");
  } else if (l == "r") pruebaRuido();
  else if (l == "t") { bascula::tara(); Serial.println("Tara hecha."); }
  else if (l.length()) Serial.println("Comandos: v <vueltas> | d <gramos> | s | r | t");
}

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println("== Fase 5: dispensado ==");
  interfaz::begin();
  btnFeed.begin();
  btnSet.begin();
  pinMode(PIN_HOPPER_REED, INPUT);
  sinfin::begin();
  lector.begin(PIN_RF_RX);
  prefs.begin("sinfin", false);
  sinfin::sentidoNormal = prefs.getBool("sentido", true);

  if (!bascula::begin()) Serial.println("ERROR: el HX711 no responde.");
  if (!bascula::calibrada()) Serial.println("AVISO: la báscula no está calibrada. Vuelve a la fase 3.");
  Serial.printf("Gramos por vuelta medidos antes: %.2f\n", prefs.getFloat("gxv", 0));
  Serial.println("Comandos: v <vueltas> | d <gramos> | s | r | t");
}

int reedAnterior = -1;

void loop() {
  btnFeed.actualizar();
  btnSet.actualizar();
  if (btnFeed.pulsacionCorta()) dispensar(RACION_BOTON);
  if (btnSet.pulsacionCorta()) { bascula::tara(); Serial.println("Tara hecha."); interfaz::pitido(40); }

  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { linea.trim(); comando(linea); linea = ""; }
    else linea += c;
  }

  // Reed: en BAJO = imán cerca = tapa de la tolva cerrada.
  int reed = digitalRead(PIN_HOPPER_REED);
  if (reed != reedAnterior) {
    reedAnterior = reed;
    Serial.println(reed == LOW ? "Tapa de la tolva CERRADA" : "Tapa de la tolva ABIERTA");
  }
}
