// Fase 3: báscula con celda de carga y HX711.
// Comandos por consola (escribe y pulsa Enter):
//   t          tara (plato vacío)
//   c 100      calibrar con una masa conocida de 100 g puesta en el plato
//   d          empezar / parar la prueba de deriva (mín. y máx. cada minuto)
// El botón SET (pulsación corta) también hace la tara.
#include <Arduino.h>
#include <HX711.h>
#include <Preferences.h>
#include "pines.h"
#include "boton.h"
#include "interfaz.h"

HX711 bascula;
Preferences prefs;
Boton btnSet(PIN_BTN_SET);

float factor = 420.0f;   // cuentas por gramo; se sobrescribe al calibrar
long offset = 0;

bool deriva = false;
float derivaMin = 1e9, derivaMax = -1e9;
uint32_t derivaInicio = 0, derivaUltimo = 0;

void tara() {
  Serial.println("Tara... no toques el plato.");
  bascula.tare(20);
  offset = bascula.get_offset();
  prefs.putLong("offset", offset);
  Serial.println("Tara hecha.");
  interfaz::pitido(50);
}

void calibrar(float gramos) {
  if (gramos <= 0) { Serial.println("Uso: c 100  (masa en gramos)"); return; }
  Serial.printf("Calibrando con %.1f g... no toques el plato.\n", gramos);
  long bruto = bascula.read_average(20) - bascula.get_offset();
  if (labs(bruto) < 1000) { Serial.println("La lectura casi no cambió. ¿Pusiste la masa? ¿Está bien cableada la celda?"); return; }
  factor = bruto / gramos;
  bascula.set_scale(factor);
  prefs.putFloat("factor", factor);
  Serial.printf("Factor guardado: %.3f cuentas/g\n", factor);
  interfaz::pitido(50, 2);
}

String linea;

void comando(const String& l) {
  if (l == "t") tara();
  else if (l.startsWith("c")) calibrar(l.substring(1).toFloat());
  else if (l == "d") {
    deriva = !deriva;
    derivaMin = 1e9; derivaMax = -1e9;
    derivaInicio = derivaUltimo = millis();
    Serial.println(deriva ? "Prueba de deriva iniciada. Deja el plato quieto una hora." : "Prueba de deriva parada.");
  } else if (l.length()) Serial.println("Comandos: t | c <gramos> | d");
}

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println("== Fase 3: báscula ==");
  interfaz::begin();
  btnSet.begin();
  prefs.begin("bascula", false);
  factor = prefs.getFloat("factor", factor);

  bascula.begin(PIN_HX_DT, PIN_HX_SCK);
  if (!bascula.wait_ready_timeout(1000)) {
    Serial.println("ERROR: el HX711 no responde. Revisa VCC, DT (GPIO32) y SCK (GPIO33).");
    interfaz::color(interfaz::ROJO);
  }
  bascula.set_scale(factor);
  if (prefs.isKey("offset")) bascula.set_offset(prefs.getLong("offset"));
  else tara();
  Serial.printf("Factor: %.3f cuentas/g\n", factor);
  Serial.println("Comandos: t = tara | c <gramos> = calibrar | d = deriva");
}

uint32_t ultimaLectura = 0;

void loop() {
  btnSet.actualizar();
  if (btnSet.pulsacionCorta()) tara();

  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { linea.trim(); comando(linea); linea = ""; }
    else linea += c;
  }

  if (millis() - ultimaLectura >= 500 && bascula.is_ready()) {
    ultimaLectura = millis();
    float g = bascula.get_units(5);
    Serial.printf("%8.1f g\n", g);
    if (deriva) {
      derivaMin = min(derivaMin, g);
      derivaMax = max(derivaMax, g);
      if (millis() - derivaUltimo >= 60000) {
        derivaUltimo = millis();
        Serial.printf("[deriva] %lu min: mín %.1f g, máx %.1f g, diferencia %.1f g\n",
                      (unsigned long)((millis() - derivaInicio) / 60000), derivaMin, derivaMax, derivaMax - derivaMin);
      }
    }
  }
}
