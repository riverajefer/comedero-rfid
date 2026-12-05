// Botón con antirrebote. Contacto a GND y pull-up externo de 10k:
// en BAJO = pulsado.
#pragma once
#include <Arduino.h>

class Boton {
 public:
  explicit Boton(int pin, uint32_t largoMs = 3000) : pin_(pin), largoMs_(largoMs) {}

  void begin() { pinMode(pin_, INPUT); estable_ = leerCrudo(); }

  // Llamar en cada vuelta de loop().
  void actualizar() {
    corto_ = largo_ = false;
    bool crudo = leerCrudo();
    uint32_t ahora = millis();
    if (crudo != ultimoCrudo_) { ultimoCrudo_ = crudo; cambio_ = ahora; }
    if (ahora - cambio_ > 30 && crudo != estable_) {
      estable_ = crudo;
      if (estable_) { desde_ = ahora; largoAvisado_ = false; }
      else if (!largoAvisado_) corto_ = true;
    }
    if (estable_ && !largoAvisado_ && ahora - desde_ >= largoMs_) {
      largo_ = true; largoAvisado_ = true;
    }
  }

  bool pulsado() const { return estable_; }        // está pulsado ahora
  bool pulsacionCorta() const { return corto_; }   // se soltó antes del tiempo largo
  bool pulsacionLarga() const { return largo_; }   // lleva largoMs pulsado (una vez)
  uint32_t msPulsado() const { return estable_ ? millis() - desde_ : 0; }

 private:
  bool leerCrudo() const { return digitalRead(pin_) == LOW; }
  int pin_;
  uint32_t largoMs_;
  bool estable_ = false, ultimoCrudo_ = false, corto_ = false, largo_ = false, largoAvisado_ = false;
  uint32_t cambio_ = 0, desde_ = 0;
};
