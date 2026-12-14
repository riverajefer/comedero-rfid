# Fase 5. Presencia, nivel de tolva y hora

[← Fase 4](fase-4.md) · [Índice](README.md) · [Fase 6 →](fase-6.md)

**Objetivo:** saber cuándo llega y se va el gato, cuánto pienso queda en la tolva y qué hora es aunque falle el Wi-Fi. El lector RFID pasa a escuchar solo cuando hay un gato delante.

**Tiempo estimado:** una tarde.

## 1. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Sensor ToF VL53L0X (módulo GY-530 o similar) | 2 | 6,00 | |
| RTC DS3231 (módulo ZS-042 o similar) | 1 | 2,00 | Opcional, pero recomendado |
| Pila CR2032 | 1 | — | Para el DS3231 |

Las resistencias de 4,7k ya venían en el lote de la fase 1.

**Ojo con el DS3231 ZS-042:** trae un circuito que intenta cargar la pila. Con una CR2032 normal (no recargable) conviene quitarle el diodo o la resistencia de carga (la de 200 Ω junto al diodo); busca «ZS-042 remove charging resistor». Si no te animas, usa una pila LIR2032 recargable.

## 2. Bus I²C

![Esquema del bus I²C](../planos/fase-5-i2c.svg)

*Esquema: [fase-5-i2c.svg](../planos/fase-5-i2c.svg). Todos los planos en [docs/planos](../planos/README.md).*

Los tres módulos comparten dos cables (SDA y SCL). Para que los dos VL53L0X no choquen (los dos salen de fábrica con la dirección 0x29), el firmware los enciende de uno en uno con sus pines XSHUT y le cambia la dirección al primero a 0x30.

Pon los tres módulos en la protoboard B, o déjalos fuera con cables (los VL53L0X irán en la torre).

| Desde | Hasta |
| --- | --- |
| GPIO21 | línea **SDA** (una tira libre de la protoboard B) |
| GPIO22 | línea **SCL** (otra tira libre) |
| SDA | 4,7k → +3V3 |
| SCL | 4,7k → +3V3 |

Solo una pareja de resistencias de 4,7k para todo el bus. Si tus VL53L0X son GY-530, ya traen sus propias pull-up: en el prototipo funcionó sin las de 4,7k.

| Módulo | VIN / VCC | GND | SDA | SCL | Otro |
| --- | --- | --- | --- | --- | --- |
| VL53L0X de presencia | +3V3 | GND | SDA | SCL | XSHUT → **GPIO18** |
| VL53L0X de nivel | +3V3 | GND | SDA | SCL | XSHUT → **GPIO19** |
| DS3231 | +3V3 | GND | SDA | SCL | SQW y 32K sin conectar |

Un 100 nF entre VCC y GND de cada módulo.

Para los VL53L0X que van en la torre usa cables de no más de 30 cm, y trenza SDA con GND y SCL con GND si se alargan.

## 3. Primera prueba en la mesa

> **Prueba mínima (opcional):** para probar un solo VL53L0X de presencia, sin RFID ni RTC, carga antes **`env:prueba_presencia`** ([firmware/src/prueba_presencia/main.cpp](../../firmware/src/prueba_presencia/main.cpp)). Solo necesita VIN, GND, SDA, SCL y XSHUT → GPIO18. Le pone la dirección 0x30, muestra la distancia cada 0,2 s y avisa cuando algo se acerca. Comandos: `p` (referencia), `v` (distancia on/off), `s` (escanear I2C).
> Con los dos sensores conectados (XSHUT de presencia → GPIO18, XSHUT de nivel → GPIO19), **`env:prueba_dos_tof`** ([firmware/src/prueba_dos_tof/main.cpp](../../firmware/src/prueba_dos_tof/main.cpp)) los enciende de uno en uno, deja presencia en 0x30 y nivel en 0x29, y muestra las dos distancias.
> Si en lugar del DS3231 usas un **DS1307** (módulo «Tiny RTC»), pruébalo con **`env:prueba_reloj`** ([firmware/src/prueba_reloj/main.cpp](../../firmware/src/prueba_reloj/main.cpp)). El DS1307 va a **5 V** (a 3,3 V no responde) y su módulo suele traer pull-up a 5 V en SDA/SCL: quítalas, porque el ESP32 solo aguanta 3,3 V; las pull-up de los GY-530 bastan para todo el bus.
> El firmware elige el reloj con `-DRELOJ_DS1307=1` en `build_flags` de [platformio.ini](../../firmware/platformio.ini) (1 = DS1307, que es el valor por defecto; 0 = DS3231). Con el DS1307, la dirección I2C del reloj también es 0x68, y el módulo suele mostrar además 0x50 (su EEPROM).

1. Carga **`env:fase5`** (código en [firmware/src/fase5/main.cpp](../../firmware/src/fase5/main.cpp)) con los dos sensores sobre la mesa mirando al techo.
2. Al arrancar debe salir:

```
I2C: 0x29 0x30 0x68
ToF presencia: OK   ToF nivel: OK
```

3. Pon en hora el DS3231 escribiendo, con la hora de tu reloj:

```
h 2026-12-05 18:30:00
```

4. Escribe `v`: durante 10 s salen las distancias de los dos sensores. Pasa la mano sobre cada uno para saber cuál es cuál, y márcalos con cinta: «PRESENCIA» y «NIVEL».

## 4. Sensores en la torre

La torre, con su cuña para el sensor de presencia, y el dispensador de cereal ya están montados desde la [fase 2](fase-2.md).

### Sensor de presencia

El sensor no mira al fondo del plato, sino **casi en horizontal por encima de él**, hacia el borde delantero del marco. Así cruza justo el sitio donde están la cabeza y el cuello del gato cuando come, y nunca ve la tapa de la fase 8 (que pasa a ras del borde del plato) ni el pienso.

> Esto cambia el diseño original, donde el sensor miraba al plato a 45°. Con la tapa, a 45° el sensor confundiría la tapa cerrada con un gato y no vería la cabeza del gato cuando come con la tapa abierta.

1. La cuña de unos **20°** ya está pegada en la cara delantera de la torre, a 150 mm sobre la base (unos 100 mm por encima del borde del plato).
2. Pega el VL53L0X de presencia en la cara inclinada de la cuña, con el sensor (la ventanita negra) libre.
3. Comprueba que mira hacia delante y un poco hacia abajo: el rayo debe pasar por encima del plato y llegar a la parte de arriba del borde delantero del marco o más allá. Si no, calza la cuña con un trozo de cartón.
4. Pasa los cables por el agujero de Ø8 de la pared delantera y llévalos por dentro de la torre, pegados a la pared delantera y luego a la derecha a esa misma altura (unos 150 mm), hasta el agujero de Ø20 de la pared derecha. Desde ahí bajan por fuera de la torre y entran en la base por el paso de cables. Por los 100 mm de abajo de la torre no debe pasar ningún cable: ahí se moverá la tapa de la fase 8. Tampoco por delante de la rampa ni junto al acople del motor.

### Sensor de nivel

Va en la **tapa del recipiente del dispensador**, no en la de la torre: el plástico del recipiente no deja medir a través.

1. Haz un agujero de Ø10 en la tapa del recipiente, en la parte fija (no en la trampilla de llenado), lo más cerca del centro que se pueda. Taladra despacio con broca para plástico o abre el agujero con un clavo caliente.
2. Pega el VL53L0X por dentro de la tapa con su ventanita negra centrada en el agujero, mirando hacia abajo, al pienso.
3. Lleva el cable por la pared trasera de la torre hasta el agujero de Ø20 con holgura: la tapa del recipiente se abre para rellenar.

## 5. Calibración y prueba

1. Reinicia el ESP32 sin nada delante: al arrancar mide la distancia de referencia (sale «Referencia de presencia: ... mm»). Si el rayo sale por delante del comedero, la referencia queda en 400 mm como máximo, para no contar a quien pase por detrás. Se considera que hay un gato cuando algo está al menos 60 mm más cerca que la referencia.
2. Pon la mano sobre el plato, a la altura de la cabeza de un gato: sale `LLEGA el gato` y los LED se ponen azules. Retírala: a los 5 s sale `SE VA el gato`.
3. Con la mano dentro, acerca la chapita: se lee. Con la mano fuera, acércala: **no** debe leerse (el lector solo escucha con presencia).
4. **Nivel de tolva:** con el recipiente vacío y su tapa puesta, escribe `n v`. Llénalo de pienso hasta unos 2 cm del borde y escribe `n l`. Cada 30 s sale el porcentaje de la tolva.
5. **Hora:** desenchufa todo 5 minutos y vuelve a enchufar: la hora debe seguir correcta.

Comandos: `p` recalibra la referencia de presencia, `n l` y `n v` guardan tolva llena y vacía, `h AAAA-MM-DD hh:mm:ss` pone en hora, `v` muestra las distancias durante 10 s.

## 6. Comprobaciones

- [ ] El escáner ve 0x29, 0x30 y 0x68.
- [ ] La presencia se detecta en cada visita del gato (prueba 10 visitas).
- [ ] Una hora con el plato vacío y la habitación con movimiento normal no da ninguna falsa llegada.
- [ ] `SE VA` sale unos 5 s después de que el gato saque la cabeza.
- [ ] La chapita solo se lee mientras hay presencia.
- [ ] El porcentaje de la tolva va de 0 % (vacía) a 100 % (llena).
- [ ] La hora sobrevive a 5 minutos sin alimentación.

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| El escáner no ve ningún dispositivo | SDA y SCL cruzados, o faltan las resistencias de 4,7k |
| Solo sale 0x29 (y 0x68) | El XSHUT de presencia (GPIO18) no está conectado: los dos sensores contestan en 0x29 |
| `ToF presencia: FALLA` | Revisa XSHUT1 y la alimentación del sensor de presencia |
| Falsas llegadas sin gato | El rayo roza el marco o ve algo que se mueve cerca: cambia un poco la inclinación, o baja `maxMm` en `include/sensores.h` |
| No detecta al gato mientras come | El rayo pasa por encima de su cabeza: baja la cuña o inclínala un poco más hacia el plato, sin llegar a ver el borde del plato |
| La hora se pierde al desenchufar | Pila agotada o sin pila; o el DS3231 se puso en hora antes de poner la pila |
