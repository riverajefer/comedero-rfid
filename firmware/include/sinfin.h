// Sinfín movido por un NEMA 17 con TMC2209 en modo standalone (1/8 de paso).
#pragma once
#include <Arduino.h>
#include "pines.h"

namespace sinfin {

constexpr long PASOS_VUELTA = 200L * 8;   // 200 pasos x 1/8 de micropaso
inline uint16_t usPorPaso = 600;          // ~1 vuelta por segundo
inline bool sentidoNormal = true;         // cambia si el sinfín gira al revés

inline void begin() {
  pinMode(PIN_EN, OUTPUT);
  digitalWrite(PIN_EN, HIGH);   // motor libre
  pinMode(PIN_STEP, OUTPUT);
  pinMode(PIN_DIR, OUTPUT);
  digitalWrite(PIN_STEP, LOW);
}

inline void activar(bool on) { digitalWrite(PIN_EN, on ? LOW : HIGH); if (on) delay(5); }

// Gira 'vueltas' (puede ser fracción). Negativo = hacia atrás. Bloqueante.
inline void girar(float vueltas) {
  bool adelante = vueltas >= 0;
  digitalWrite(PIN_DIR, adelante == sentidoNormal ? HIGH : LOW);
  delayMicroseconds(5);
  long pasos = lroundf(fabsf(vueltas) * PASOS_VUELTA);
  // Arranque suave: los primeros pasos van más lentos.
  for (long i = 0; i < pasos; i++) {
    uint16_t us = usPorPaso;
    if (i < 200) us = usPorPaso + (200 - i) * 4;
    digitalWrite(PIN_STEP, HIGH);
    delayMicroseconds(3);
    digitalWrite(PIN_STEP, LOW);
    delayMicroseconds(us);
  }
}

}  // namespace sinfin
