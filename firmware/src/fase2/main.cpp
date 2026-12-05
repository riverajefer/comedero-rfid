// Fase 2: lector RFID RDM6300.
// - Muestra cada chapita leída y si está autorizada.
// - Alta: mantén SET pulsado y acerca la chapita.
// - Comandos por consola: l = listar, b = borrar todas, e = estadísticas.
#include <Arduino.h>
#include "pines.h"
#include "boton.h"
#include "interfaz.h"
#include "rdm6300.h"
#include "chapitas.h"

Rdm6300 lector(Serial2);
Chapitas chapitas;
Boton btnSet(PIN_BTN_SET);

uint32_t lecturas = 0, autorizadas = 0, rechazadas = 0;
uint32_t apagarLedEn = 0;

void listar() {
  Serial.printf("Chapitas autorizadas: %d\n", chapitas.cantidad());
  for (int i = 0; i < chapitas.cantidad(); i++)
    Serial.printf("  %d. %s\n", i + 1, Rdm6300::aTexto(chapitas.en(i)).c_str());
}

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println("== Fase 2: lector RFID ==");
  interfaz::begin();
  btnSet.begin();
  chapitas.begin();
  lector.begin(PIN_RF_RX);
  listar();
  Serial.println("Acerca una chapita. Para darla de alta, mantén SET pulsado mientras la acercas.");
}

void loop() {
  btnSet.actualizar();

  // Comandos por consola
  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'l') listar();
    else if (c == 'b') { chapitas.borrarTodas(); Serial.println("Lista borrada."); }
    else if (c == 'e') Serial.printf("Lecturas: %lu  autorizadas: %lu  rechazadas: %lu  tramas con error: %lu\n",
                                     (unsigned long)lecturas, (unsigned long)autorizadas,
                                     (unsigned long)rechazadas, (unsigned long)lector.errores());
  }

  // Mientras SET está pulsado, LEDs en azul (modo alta).
  static bool modoAlta = false;
  if (btnSet.pulsado() != modoAlta) {
    modoAlta = btnSet.pulsado();
    interfaz::color(modoAlta ? interfaz::AZUL : interfaz::APAGADO);
  }

  uint64_t tag;
  if (lector.leer(tag)) {
    lecturas++;
    String txt = Rdm6300::aTexto(tag);
    if (btnSet.pulsado()) {
      if (chapitas.agregar(tag)) { Serial.printf("ALTA: %s\n", txt.c_str()); interfaz::pitido(60, 3); }
      else Serial.printf("No se dio de alta %s (ya estaba o la lista está llena)\n", txt.c_str());
    } else if (chapitas.autorizada(tag)) {
      autorizadas++;
      Serial.printf("[%8lu ms] %s  AUTORIZADA\n", (unsigned long)millis(), txt.c_str());
      interfaz::color(interfaz::VERDE);
      interfaz::pitido(60);
    } else {
      rechazadas++;
      Serial.printf("[%8lu ms] %s  no autorizada\n", (unsigned long)millis(), txt.c_str());
      interfaz::color(interfaz::ROJO);
    }
    apagarLedEn = millis() + 1500;
  }

  if (apagarLedEn && millis() > apagarLedEn && !btnSet.pulsado()) {
    interfaz::color(interfaz::APAGADO);
    apagarLedEn = 0;
  }
}
