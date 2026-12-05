// Sensores ToF VL53L0X: presencia del gato (torre) y nivel de la tolva.
#pragma once
#include <Arduino.h>
#include <Wire.h>
#include <VL53L0X.h>
#include <Preferences.h>
#include "pines.h"

namespace sensores {

inline VL53L0X tofPresencia;  // queda en 0x30
inline VL53L0X tofNivel;      // queda en 0x29

// Enciende los dos sensores uno a uno para darles direcciones distintas.
// Devuelve una máscara: bit 0 = presencia OK, bit 1 = nivel OK.
inline int begin() {
  Wire.begin(PIN_SDA, PIN_SCL);
  pinMode(PIN_XSHUT1, OUTPUT);
  pinMode(PIN_XSHUT2, OUTPUT);
  digitalWrite(PIN_XSHUT1, LOW);
  digitalWrite(PIN_XSHUT2, LOW);
  delay(10);

  int ok = 0;
  digitalWrite(PIN_XSHUT1, HIGH);
  delay(10);
  tofPresencia.setTimeout(100);
  if (tofPresencia.init()) {
    tofPresencia.setAddress(0x30);
    tofPresencia.startContinuous(0);
    ok |= 1;
  }
  digitalWrite(PIN_XSHUT2, HIGH);
  delay(10);
  tofNivel.setTimeout(100);
  if (tofNivel.init()) {
    tofNivel.startContinuous(0);
    ok |= 2;
  }
  return ok;
}

// Lista las direcciones I2C que responden.
inline void escanearI2C(Print& out) {
  out.print("I2C:");
  int n = 0;
  for (uint8_t a = 1; a < 127; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) { out.printf(" 0x%02X", a); n++; }
  }
  out.println(n ? "" : " ningún dispositivo");
}

// Lectura en mm; devuelve -1 si no hay medida (fuera de rango o error).
inline int leerMm(VL53L0X& s) {
  uint16_t d = s.readRangeContinuousMillimeters();
  if (s.timeoutOccurred() || d >= 2000) return -1;
  return d;
}

// Detecta al gato comparando con lo que ve el sensor sin nadie delante.
// El sensor mira casi en horizontal (unos 20° hacia abajo) por encima del plato,
// hacia el borde delantero: así nunca ve la tapa ni el fondo del plato.
class Presencia {
 public:
  int margenMm = 60;          // cuánto más cerca que la referencia para contar como gato
  int maxMm = 400;            // la referencia nunca pasa de aquí: ignora lo que esté lejos
  uint32_t salidaMs = 5000;   // tiempo sin detectar para dar por ido al gato

  // Mide la referencia sin nadie delante.
  void calibrar() {
    long suma = 0; int n = 0;
    for (int i = 0; i < 20; i++) { int d = leerMm(tofPresencia); if (d > 0) { suma += d; n++; } }
    base_ = n ? min((int)(suma / n), maxMm) : maxMm;
  }
  int base() const { return base_; }
  int ultima() const { return ultima_; }

  // Llamar a menudo. Devuelve true si el gato está.
  bool actualizar() {
    ultima_ = leerMm(tofPresencia);
    bool cerca = ultima_ > 0 && ultima_ < base_ - margenMm;
    seguidas_ = cerca ? seguidas_ + 1 : 0;
    if (seguidas_ >= 3) { presente_ = true; vistoMs_ = millis(); }
    if (presente_ && millis() - vistoMs_ > salidaMs) presente_ = false;
    return presente_;
  }
  bool presente() const { return presente_; }
  // Detectado en este mismo instante (sin esperar los 5 s de salida).
  bool detectadoAhora() const { return seguidas_ >= 2; }

 private:
  int base_ = 400, ultima_ = -1, seguidas_ = 0;
  bool presente_ = false;
  uint32_t vistoMs_ = 0;
};

// Nivel de la tolva en %, a partir de la distancia del sensor al pienso.
class NivelTolva {
 public:
  void begin() {
    p_.begin("tolva", false);
    llenaMm_ = p_.getInt("llena", 30);
    vaciaMm_ = p_.getInt("vacia", 150);
  }
  void calibrarLlena() { llenaMm_ = medir(); p_.putInt("llena", llenaMm_); }
  void calibrarVacia() { vaciaMm_ = medir(); p_.putInt("vacia", vaciaMm_); }
  int llenaMm() const { return llenaMm_; }
  int vaciaMm() const { return vaciaMm_; }

  // Devuelve 0–100, o -1 si no hay lectura.
  int porcentaje() {
    int d = medir();
    if (d < 0) return -1;
    if (vaciaMm_ <= llenaMm_) return -1;
    long pct = 100L * (vaciaMm_ - d) / (vaciaMm_ - llenaMm_);
    return constrain(pct, 0L, 100L);
  }

 private:
  int medir() {
    long suma = 0; int n = 0;
    for (int i = 0; i < 5; i++) { int d = leerMm(tofNivel); if (d > 0) { suma += d; n++; } }
    return n ? suma / n : -1;
  }
  Preferences p_;
  int llenaMm_ = 30, vaciaMm_ = 150;
};

}  // namespace sensores
