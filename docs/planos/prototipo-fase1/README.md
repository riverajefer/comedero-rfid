# Planos eléctricos del prototipo básico (fase 1)

Sin lector RFID, sin tapa del plato y sin sensor de presencia. Mismos pines que el comedero completo.

**Colores de los cables:** rojo +12V · naranja +5V · amarillo +3V3 · negro GND · azul señales · verde bus I²C · morado motores.

Se generan con `python3 tools/planos/prototipo_fase1.py`.

## Vista general: árbol de alimentación

![Vista general: árbol de alimentación](1-general-alimentacion.svg)

De dónde sale la energía de cada módulo: el riel de 12 V alimenta solo el motor del dispensador y el buck; el 5 V, la lógica de 5 V y el reloj; y el 3,3 V del regulador del ESP32, los sensores.

## Vista general: señales del ESP32

![Vista general: señales del ESP32](2-senales.svg)

Los 14 GPIO que usa este prototipo, agrupados por módulo. Son los mismos del comedero completo; los pines reservados se quedan sin conectar.

## Alimentación

![Alimentación](3-alimentacion.svg)

La fuente entra por J1, pasa por el fusible F1 y el diodo D1 (protección de polaridad) y forma el riel de 12 V, que solo alimenta el motor y el buck. El buck lo baja a 5 V y el 3,3 V sale del regulador del ESP32. Nunca USB y el puente de 5V a la vez. Sin lector RFID no hace falta el filtro LC del +5V_RF.

## LEDs, zumbador y botones

![LEDs, zumbador y botones](4-interfaz.svg)

El 74AHCT125 sube la señal de 3,3 V del GPIO23 a 5 V para la cadena de tres WS2812B. El GPIO4 activa el zumbador a través del transistor Q1. Cada botón une su GPIO a GND, con una resistencia de 10 kΩ que lo mantiene en alto cuando está suelto.

## Báscula

![Báscula](5-bascula.svg)

La celda de carga va al HX711 por sus cuatro hilos de color. El HX711 se alimenta a 3,3 V y entrega la lectura al ESP32 por DT (GPIO32) y SCK (GPIO33).

## Bus I²C: sensor de nivel y reloj

![Bus I²C: sensor de nivel y reloj](6-i2c.svg)

El sensor de nivel y el reloj comparten SDA (GPIO21) y SCL (GPIO22). Con un solo VL53L0X no hay que cambiar direcciones: queda en 0x29, y su XSHUT va al GPIO19 para poder reiniciarlo y para no recablear cuando se añada el sensor de presencia.

## Dispensador y reed de la tapa de la torre

![Dispensador y reed de la tapa de la torre](7-dispensado.svg)

El TMC2209 recibe STEP, DIR y EN del ESP32 y mueve el NEMA 17 a 1/8 de paso (MS1 y MS2 a GND). Su potencia sale directamente del riel de 12 V con un condensador de 100 µF pegado al driver; la lógica va a 3,3 V. El reed lleva el GPIO39 a GND cuando el imán de la tapa de la torre está cerca.
