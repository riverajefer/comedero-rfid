// LEDs WS2812B y zumbador.
#pragma once
#include <Adafruit_NeoPixel.h>
#include "pines.h"

namespace interfaz {

inline Adafruit_NeoPixel leds(NUM_LEDS, PIN_LED_DIN, NEO_GRB + NEO_KHZ800);

constexpr uint32_t APAGADO  = 0x000000;
constexpr uint32_t ROJO     = 0x300000;
constexpr uint32_t VERDE    = 0x003000;
constexpr uint32_t AZUL     = 0x000030;
constexpr uint32_t AMARILLO = 0x281800;
constexpr uint32_t BLANCO   = 0x202020;

inline void begin() {
  leds.begin();
  leds.clear();
  leds.show();
  pinMode(PIN_BUZ, OUTPUT);
  digitalWrite(PIN_BUZ, LOW);
}

inline void color(uint32_t c) {
  for (int i = 0; i < NUM_LEDS; i++) leds.setPixelColor(i, c);
  leds.show();
}

inline void colorLed(int i, uint32_t c) {
  leds.setPixelColor(i, c);
  leds.show();
}

// Pitido bloqueante (zumbador activo de 5 V: basta con encenderlo).
inline void pitido(uint16_t ms = 80, uint8_t veces = 1) {
  for (uint8_t i = 0; i < veces; i++) {
    digitalWrite(PIN_BUZ, HIGH);
    delay(ms);
    digitalWrite(PIN_BUZ, LOW);
    if (i + 1 < veces) delay(ms);
  }
}

}  // namespace interfaz
