// Báscula HX711 con la calibración guardada en la fase 4.
#pragma once
#include <HX711.h>
#include <Preferences.h>
#include "pines.h"

namespace bascula {

inline HX711 hx;
inline Preferences prefs;

inline bool begin() {
  prefs.begin("bascula", false);
  hx.begin(PIN_HX_DT, PIN_HX_SCK);
  bool ok = hx.wait_ready_timeout(1000);
  hx.set_scale(prefs.getFloat("factor", 420.0f));
  if (prefs.isKey("offset")) hx.set_offset(prefs.getLong("offset"));
  else if (ok) hx.tare(20);
  return ok;
}

inline bool calibrada() { return prefs.isKey("factor"); }

inline void tara() {
  hx.tare(20);
  prefs.putLong("offset", hx.get_offset());
}

// Peso en gramos (media de n lecturas; a 10 Hz, 5 lecturas tardan ~0,5 s).
inline float gramos(int n = 5) {
  if (!hx.wait_ready_timeout(500)) return NAN;
  return hx.get_units(n);
}

}  // namespace bascula
