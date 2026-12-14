// Prueba aislada de la celda de carga con el HX711.
// Solo necesita el ESP32, el HX711 y la celda: sin LEDs, botones, motor ni tapa.
//
// Conexión (protoboard):
//   HX711 VCC -> 3V3 del ESP32        HX711 GND -> GND
//   HX711 DT  -> GPIO32               HX711 SCK -> GPIO33
//   Celda rojo -> E+   negro -> E-   blanco -> A-   verde -> A+
//
// Monitor serie a 115200 baudios. Escribe el comando y pulsa Enter:
//   t        tara (sin nada encima, o con el plato vacío)
//   c 100    calibrar con una masa conocida de 100 g encima
//   r        mostrar también las cuentas crudas (on/off)
//   b        borrar la calibración guardada
// La tara y el factor se guardan en la memoria del ESP32 (los mismos que usa la fase 4).
#include <Arduino.h>
#include <HX711.h>
#include <Preferences.h>

constexpr int PIN_HX_DT  = 32;   // mismos pines que el comedero (pines.h)
constexpr int PIN_HX_SCK = 33;

HX711 hx;
Preferences prefs;
float factor = 420.0f;   // cuentas por gramo; valor provisional hasta calibrar
bool verCrudo = true;
String linea;

// Con el HX711 sin alimentar o DT suelto, las lecturas salen -1 (o 0): no son una tara válida.
bool offsetValido(long o) { return o != -1 && o != 0; }

void tara() {
  if (!hx.wait_ready_timeout(1000)) { Serial.println("No se hizo la tara: el HX711 no responde."); return; }
  Serial.println("Tara... no toques la celda.");
  long o = hx.read_average(20);
  if (!offsetValido(o)) { Serial.printf("No se hizo la tara: lectura %ld no válida. Revisa VCC, GND, DT y SCK.\n", o); return; }
  hx.set_offset(o);
  prefs.putLong("offset", o);
  Serial.printf("Tara hecha (offset %ld).\n", hx.get_offset());
}

void calibrar(float gramos) {
  if (gramos <= 0) { Serial.println("Uso: c 100  (masa en gramos)"); return; }
  Serial.printf("Calibrando con %.1f g... no toques la celda.\n", gramos);
  long neto = hx.read_average(20) - hx.get_offset();
  if (labs(neto) < 1000) {
    Serial.println("La lectura casi no cambió. ¿Pusiste la masa? ¿Hiciste la tara antes? ¿Están bien los cables de la celda?");
    return;
  }
  factor = neto / gramos;
  hx.set_scale(factor);
  prefs.putFloat("factor", factor);
  Serial.printf("Factor guardado: %.3f cuentas/g. Quita la masa: debe volver a ~0 g.\n", factor);
  if (factor < 0) Serial.println("Ojo: el factor es negativo. Funciona igual, pero si quieres que sea positivo intercambia A+ y A-.");
}

void comando(String l) {
  l.trim();
  if (l == "t") tara();
  else if (l.startsWith("c")) calibrar(l.substring(1).toFloat());
  else if (l == "r") { verCrudo = !verCrudo; Serial.printf("Cuentas crudas: %s\n", verCrudo ? "ON" : "OFF"); }
  else if (l == "b") {
    prefs.remove("factor"); prefs.remove("offset");
    factor = 420.0f; hx.set_scale(factor);
    Serial.println("Calibración borrada. Haz t y luego c <gramos>.");
  } else if (l.length()) Serial.println("Comandos: t | c <gramos> | r | b");
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("== Prueba de la celda de carga (HX711) ==");
  prefs.begin("bascula", false);
  hx.begin(PIN_HX_DT, PIN_HX_SCK);
  bool listo = hx.wait_ready_timeout(1000);
  if (!listo) {
    Serial.printf("ERROR: el HX711 no responde. Revisa VCC, GND, DT (GPIO%d) y SCK (GPIO%d).\n", PIN_HX_DT, PIN_HX_SCK);
  }
  factor = prefs.getFloat("factor", factor);
  hx.set_scale(factor);
  long guardado = prefs.isKey("offset") ? prefs.getLong("offset") : 0;
  if (offsetValido(guardado)) hx.set_offset(guardado);
  else {
    if (prefs.isKey("offset")) { prefs.remove("offset"); Serial.println("La tara guardada no era válida; se descarta."); }
    if (listo) tara();
    else Serial.println("Sin tara: cuando el HX711 responda, escribe t.");
  }
  Serial.printf("Factor: %.3f cuentas/g %s\n", factor, prefs.isKey("factor") ? "(guardado)" : "(provisional, sin calibrar)");
  Serial.println("Comandos: t = tara | c <gramos> = calibrar | r = cuentas crudas | b = borrar calibración");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { if (linea.length()) comando(linea); linea = ""; }
    else linea += c;
  }

  static uint32_t ultimo = 0;
  if (millis() - ultimo >= 500) {
    ultimo = millis();
    if (!hx.wait_ready_timeout(200)) {
      Serial.println("HX711 sin respuesta");
      return;
    }
    long crudo = hx.read_average(5);
    if (crudo == -1) { Serial.println("HX711 lee -1: ¿sin alimentación o DT suelto?"); return; }
    float g = (crudo - hx.get_offset()) / factor;
    if (verCrudo) Serial.printf("Peso: %8.1f g    crudo: %9ld   neto: %8ld\n", g, crudo, crudo - hx.get_offset());
    else Serial.printf("Peso: %8.1f g\n", g);
  }
}
