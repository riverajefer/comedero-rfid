// Tapa corrediza del plato: 28BYJ-48 + ULN2003 y dos finales de carrera.
#pragma once
#include <Arduino.h>
#include <Preferences.h>
#include "pines.h"

namespace tapa {

// Medio paso: 8 fases, ~4096 pasos por vuelta del eje de salida.
constexpr uint8_t SECUENCIA[8][4] = {
  {1, 0, 0, 0}, {1, 1, 0, 0}, {0, 1, 0, 0}, {0, 1, 1, 0},
  {0, 0, 1, 0}, {0, 0, 1, 1}, {0, 0, 0, 1}, {1, 0, 0, 1}};
constexpr int PINES[4] = {PIN_LID_IN1, PIN_LID_IN2, PIN_LID_IN3, PIN_LID_IN4};

inline uint16_t usAbrir = 900;      // ~1100 pasos/s
inline uint16_t usCerrar = 1600;    // cierra más despacio
inline long maxPasos = 10000;       // si no llega al final de carrera en estos pasos, falla
inline bool sentidoNormal = true;   // cambia si la tapa se mueve al revés
inline Preferences prefs;

enum class Resultado { OK, SIN_FINAL, OBSTACULO };

inline const char* texto(Resultado r) {
  switch (r) {
    case Resultado::OK: return "OK";
    case Resultado::SIN_FINAL: return "no llegó al final de carrera";
    default: return "obstáculo: se detuvo";
  }
}

inline int fase_ = 0;

inline bool abierta() { return digitalRead(PIN_LID_OPEN) == LOW; }
inline bool cerrada() { return digitalRead(PIN_LID_CLOSED) == LOW; }

inline void apagarBobinas() { for (int p : PINES) digitalWrite(p, LOW); }

inline void begin() {
  for (int p : PINES) pinMode(p, OUTPUT);
  apagarBobinas();
  pinMode(PIN_LID_OPEN, INPUT);    // pull-up externo de 10k
  pinMode(PIN_LID_CLOSED, INPUT);  // pull-up externo de 10k
  prefs.begin("tapa", false);
  sentidoNormal = prefs.getBool("sentido", true);
}

inline void invertirSentido() {
  sentidoNormal = !sentidoNormal;
  prefs.putBool("sentido", sentidoNormal);
}

inline void paso(int dir) {
  fase_ = (fase_ + (dir > 0 ? 1 : 7)) % 8;
  for (int i = 0; i < 4; i++) digitalWrite(PINES[i], SECUENCIA[fase_][i]);
}

// Mueve hasta el final de carrera. 'obstaculo' se consulta cada 64 pasos;
// si devuelve true, se para.
inline Resultado mover(bool haciaAbrir, uint16_t us, bool (*obstaculo)() = nullptr) {
  bool (*llego)() = haciaAbrir ? abierta : cerrada;
  int dir = (haciaAbrir == sentidoNormal) ? 1 : -1;
  Resultado r = Resultado::SIN_FINAL;
  for (long i = 0; i < maxPasos; i++) {
    if (llego()) { r = Resultado::OK; break; }
    if (obstaculo && (i % 64) == 0 && obstaculo()) { r = Resultado::OBSTACULO; break; }
    paso(dir);
    delayMicroseconds(i < 300 ? us + (300 - i) * 3 : us);  // arranque suave
  }
  apagarBobinas();
  return r;
}

inline Resultado abrir() { return mover(true, usAbrir); }
inline Resultado cerrar(bool (*obstaculo)() = nullptr) { return mover(false, usCerrar, obstaculo); }

}  // namespace tapa
