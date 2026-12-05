// Dispensado por peso: gira el sinfín en tandas cortas hasta llegar a los gramos pedidos.
#pragma once
#include <Arduino.h>
#include "bascula.h"
#include "sinfin.h"

namespace dispensador {

enum class Resultado { OK, ATASCO, SIN_BASCULA };

struct Informe {
  Resultado resultado;
  float gramos;      // lo que subió la báscula
  float vueltas;     // vueltas dadas hacia delante
  uint32_t ms;
};

inline const char* texto(Resultado r) {
  switch (r) {
    case Resultado::OK: return "OK";
    case Resultado::ATASCO: return "ATASCO o tolva vacía";
    default: return "báscula sin lectura";
  }
}

inline Informe dispensar(float objetivo, Print* log = nullptr) {
  uint32_t t0 = millis();
  float inicio = bascula::gramos(10);
  if (std::isnan(inicio)) return {Resultado::SIN_BASCULA, 0, 0, 0};

  sinfin::activar(true);
  float anterior = inicio, servido = 0, vueltas = 0, sinSubir = 0;
  int reintentos = 0;
  Resultado res = Resultado::OK;

  while (objetivo - servido > 0.5f) {
    float falta = objetivo - servido;
    float tanda = falta > 10 ? 0.5f : falta > 4 ? 0.25f : 0.125f;
    sinfin::girar(tanda);
    vueltas += tanda;
    delay(400);  // deja caer y asentar el pienso
    float ahora = bascula::gramos(5);
    if (std::isnan(ahora)) { res = Resultado::SIN_BASCULA; break; }
    servido = ahora - inicio;
    if (log) log->printf("  tanda %.3f v -> %.1f g de %.1f\n", tanda, servido, objetivo);

    if (ahora - anterior < 0.5f) sinSubir += tanda; else sinSubir = 0;
    anterior = ahora;

    if (sinSubir >= 3) {  // 3 vueltas sin que suba: atasco o tolva vacía
      if (++reintentos > 2) { res = Resultado::ATASCO; break; }
      if (log) log->println("  no sube: retrocedo media vuelta y reintento");
      sinfin::girar(-0.5f);
      sinSubir = 0;
    }
  }
  sinfin::activar(false);
  return {res, servido, vueltas, millis() - t0};
}

}  // namespace dispensador
