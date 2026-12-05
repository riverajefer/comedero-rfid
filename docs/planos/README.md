# Planos eléctricos

Esquemas del prototipo, con el mismo mapa de pines que la [guía de montaje](../guia/README.md) y el firmware ([pines.h](../../firmware/include/pines.h)).

**Colores de los cables:** rojo +12V · naranja +5V · naranja oscuro +5V_RF (solo lector) · amarillo +3V3 · negro GND · azul señales · verde bus I²C · morado motores. Los cables que se cruzan sin punto no se tocan; un punto es una unión. El símbolo de tierra (tres rayas) es una conexión a GND.

Los SVG se generan con `python3 tools/planos/exportar.py`: para cambiar un plano, edita `tools/planos/sheets.py` y vuelve a ejecutarlo.

## Vista general · árbol de alimentación

![Vista general · árbol de alimentación](general-alimentacion.svg)

De dónde sale la energía de cada módulo: el riel de 12 V alimenta solo el motor del sinfín y el buck; el 5 V, la lógica de 5 V y los motores pequeños; el 5 V filtrado, solo el lector; y el 3,3 V del regulador del ESP32, los sensores.

## Vista general · señales del ESP32

![Vista general · señales del ESP32](general-senales.svg)

Los 21 GPIO que usa el comedero, agrupados por módulo y fase. Coincide con docs/hardware/pines.md y firmware/include/pines.h.

## Fase 1 · Alimentación

![Fase 1 · Alimentación](fase-1-alimentacion.svg)

La fuente entra por J1, pasa por el fusible F1 y el diodo D1 (protección de polaridad) y forma el riel de 12 V. El buck lo baja a 5 V; una bobina y dos condensadores separan un 5 V limpio solo para el lector. El 3,3 V sale del regulador del ESP32. Nunca USB y el puente de 5V a la vez.

## Fase 1 · LEDs, zumbador y botones

![Fase 1 · LEDs, zumbador y botones](fase-1-interfaz.svg)

El 74AHCT125 sube la señal de 3,3 V del GPIO23 a 5 V para la cadena de tres WS2812B. El GPIO4 activa el zumbador a través del transistor Q1. Cada botón une su GPIO a GND, con una resistencia de 10 kΩ que lo mantiene en alto cuando está suelto.

## Fase 3 · Lector RFID

![Fase 3 · Lector RFID](fase-3-rfid.svg)

El RDM6300 se alimenta del +5V_RF filtrado. Su salida TX es de 5 V, así que pasa por un divisor de 10 kΩ y 20 kΩ antes de llegar al GPIO16. La antena va a ANT1 y ANT2 y no tiene polaridad.

## Fase 4 · Báscula

![Fase 4 · Báscula](fase-4-bascula.svg)

La celda de carga va al HX711 por sus cuatro hilos de color. El HX711 se alimenta a 3,3 V y entrega la lectura al ESP32 por DT (GPIO32) y SCK (GPIO33).

## Fase 5 · Bus I²C: presencia, nivel y reloj

![Fase 5 · Bus I²C: presencia, nivel y reloj](fase-5-i2c.svg)

Los tres módulos comparten SDA (GPIO21) y SCL (GPIO22) con una sola pareja de pull-ups. Los dos VL53L0X salen de fábrica con la misma dirección: el firmware los enciende uno a uno con XSHUT (GPIO18 y GPIO19) y cambia el de presencia a 0x30.

## Fase 6 · Sinfín y reed de la tolva

![Fase 6 · Sinfín y reed de la tolva](fase-6-dispensado.svg)

El TMC2209 recibe STEP, DIR y EN del ESP32 y mueve el NEMA 17 a 1/8 de paso (MS1 y MS2 a GND). Su potencia sale directamente del riel de 12 V con un condensador de 100 µF pegado al driver; la lógica va a 3,3 V. El reed de la tolva lleva el GPIO39 a GND cuando el imán está cerca.

## Fase 8 · Tapa del plato

![Fase 8 · Tapa del plato](fase-8-tapa.svg)

Cuatro GPIO mueven el 28BYJ-48 a través de la placa ULN2003, alimentada a 5 V. Los dos finales de carrera KW12 llevan su GPIO a GND al pulsarse (contacto NO-COM), con pull-up de 10 kΩ y un condensador de 100 nF contra rebotes.
