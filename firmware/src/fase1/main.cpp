// Fase 1: alimentación, ESP32 e interfaz.
// Prueba los LEDs, el zumbador y los dos botones.
// Abre la consola serie a 115200 baudios.
#include <Arduino.h>
#include "pines.h"
#include "boton.h"
#include "interfaz.h"

Boton btnFeed(PIN_BTN_FEED);
Boton btnSet(PIN_BTN_SET);

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println("== Fase 1: prueba de interfaz ==");

  interfaz::begin();
  btnFeed.begin();
  btnSet.begin();

  // Secuencia de arranque: rojo, verde, azul, blanco.
  const uint32_t colores[] = {interfaz::ROJO, interfaz::VERDE, interfaz::AZUL, interfaz::BLANCO};
  const char* nombres[] = {"rojo", "verde", "azul", "blanco"};
  for (int i = 0; i < 4; i++) {
    Serial.printf("LEDs en %s\n", nombres[i]);
    interfaz::color(colores[i]);
    delay(700);
  }
  interfaz::color(interfaz::APAGADO);

  Serial.println("Pitido de prueba");
  interfaz::pitido(150);

  Serial.printf("Botón RACIÓN (GPIO%d) al arrancar: %s\n", PIN_BTN_FEED, btnFeed.pulsado() ? "PULSADO (revisa el pull-up)" : "suelto");
  Serial.printf("Botón SET    (GPIO%d) al arrancar: %s\n", PIN_BTN_SET, btnSet.pulsado() ? "PULSADO (revisa el pull-up)" : "suelto");
  Serial.println("Pulsa los botones. Cada pulsación se cuenta una sola vez.");
}

uint32_t cuentaFeed = 0, cuentaSet = 0;
uint32_t ultimoLatido = 0;

void loop() {
  btnFeed.actualizar();
  btnSet.actualizar();

  if (btnFeed.pulsacionCorta()) {
    cuentaFeed++;
    Serial.printf("RACIÓN pulsado (%lu veces)\n", (unsigned long)cuentaFeed);
    interfaz::colorLed(0, interfaz::VERDE);
    interfaz::pitido(40);
  }
  if (btnSet.pulsacionCorta()) {
    cuentaSet++;
    Serial.printf("SET pulsado (%lu veces)\n", (unsigned long)cuentaSet);
    interfaz::colorLed(2, interfaz::AZUL);
    interfaz::pitido(40, 2);
  }
  if (btnFeed.pulsacionLarga()) Serial.println("RACIÓN: pulsación larga (3 s)");
  if (btnSet.pulsacionLarga())  Serial.println("SET: pulsación larga (3 s)");

  // Latido: el LED del centro parpadea para ver que el programa sigue vivo.
  if (millis() - ultimoLatido > 1000) {
    ultimoLatido = millis();
    static bool on = false;
    on = !on;
    interfaz::colorLed(1, on ? interfaz::AMARILLO : interfaz::APAGADO);
    interfaz::colorLed(0, interfaz::APAGADO);
    interfaz::colorLed(2, interfaz::APAGADO);
  }
}
