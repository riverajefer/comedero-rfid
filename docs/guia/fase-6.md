# Fase 6. Dispensado

[← Fase 5](fase-5.md) · [Índice](README.md) · [Fase 7 →](fase-7.md)

**Objetivo:** servir una ración por gramos: el sinfín gira en tandas cortas hasta que la báscula marca lo pedido, y si se atasca lo detecta y avisa.

**Tiempo estimado:** un fin de semana (lo que más lleva es la parte mecánica).

## 1. Decide el dosificador antes de comprar

En el diseño, el sinfín (P12) y su tubo (P11) son piezas impresas. Para el prototipo hay tres caminos:

| Opción | Qué hace falta | Ventajas | Inconvenientes |
| --- | --- | --- | --- |
| **A. Imprimir solo P11, P12 y P13** (recomendada) | Una impresora o un servicio de impresión local; el PETG ya está comprado | Es la pieza del diseño final: lo que midas sirve para siempre | Depende de conseguir quien imprima |
| B. Dispensador de cereales de pared | Uno de rueda de paletas de goma (~10 USD) y un acople de eje de 5 mm | Robusto y apto para alimentos | Mide en «paletas», no en vueltas; hay que adaptar el eje |
| C. Rueda de paletas de cartón | Cartón, un tubo de cartón grueso y un acople | Casi gratis | Se desgasta y el pienso aceitoso ablanda el cartón |

El firmware sirve para las tres: solo cuenta vueltas del motor y mira la báscula.

## 2. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Motor NEMA 17, 42 × 42 × 40 mm, 1,5 A, eje D de 5 mm | 1 | 9,00 | Con su cable de 4 hilos |
| Driver TMC2209 (módulo tipo StepStick) | 1 | 4,00 | |
| Reed switch + imán | 1 | 0,80 | Normalmente abierto |
| Condensador 100 µF/25 V | 1 | — | Ya en el lote |
| Dosificador según la opción elegida | 1 | por definir | |

## 3. Cableado del TMC2209

![Esquema del sinfín y el reed](../planos/fase-6-dispensado.svg)

*Esquema: [fase-6-dispensado.svg](../planos/fase-6-dispensado.svg). Todos los planos en [docs/planos](../planos/README.md).*

Pon el TMC2209 en la protoboard A, lejos del RDM6300.

**Potencia (fuera de la protoboard):** lleva un par de cables de 20 AWG desde las regletas +12V y GND hasta el driver.

| Pin del TMC2209 | Va a |
| --- | --- |
| VM (VMOT) | +12V, con el 100 µF/25 V soldado o pinchado justo entre VM y GND |
| GND (junto a VM) | GND |
| VIO (VDD) | +3V3 |
| GND (junto a VIO) | GND |
| EN | **GPIO27**, y 10k → +3V3 (el motor queda libre al arrancar) |
| STEP | **GPIO26** |
| DIR | **GPIO25** |
| MS1 | GND |
| MS2 | GND |
| PDN_UART, CLK, SPREAD | sin conectar |
| 1A, 1B | una bobina del motor |
| 2A, 2B | la otra bobina |

Con MS1 y MS2 a GND el driver trabaja a 1/8 de paso (1600 pasos por vuelta) y en stealthChop, el modo silencioso.

**Identificar las bobinas:** mide la resistencia entre los cuatro hilos del motor. Los dos que dan unos pocos ohmios (1–3 Ω) son una bobina; los otros dos, la otra. Entre hilos de bobinas distintas no hay continuidad.

## 4. Ajuste de la corriente (VREF)

1. Con el **motor desconectado**, enchufa la fuente (12 V y 3V3 presentes).
2. Mide entre el potenciómetro del TMC2209 (pon la punta roja sobre el tornillo) y GND.
3. Gíralo con un destornillador de plástico o cerámico hasta **1,0 V**. Equivale a unos 0,7 A eficaces: de sobra para el sinfín y el motor apenas se calienta.
4. Desenchufa. Conecta el motor. **Nunca** conectes o desconectes el motor con la fuente enchufada.

## 5. Reed de la tolva

| Desde | Hasta |
| --- | --- |
| Una pata del reed | GND |
| Otra pata del reed | **GPIO39**, y 10k → +3V3 |

El imán ya va pegado en una esquina de la tapa de la torre ([fase 2](fase-2.md)). Pega el reed por dentro, en el borde de arriba de la pared de la torre que queda debajo del imán, de modo que queden enfrentados con la tapa puesta.

## 6. Dosificador y motor en la torre

La tolva, el estante del sinfín, la placa del motor y la rampa ya están en la torre desde la [fase 2](fase-2.md). Aquí se monta lo que se mueve. Trabaja por la puerta trasera de la torre.

```
     ┌──────────────┐  tapa de la torre (imán y sensor de nivel)
     │\    tolva   /│
     │ \  1,7 L   / │
     │  \        /  │
     │   └──┬───┘   │
     │ ┌────┴───┐ ┃ │
     │ │ sinfín ├─┨◄── NEMA 17 en su placa de MDF
     ├─┴┬───────┴─┸─┤  estante (hueco 36 × 26 bajo la salida del tubo)
     │  └╲ rampa    │
  ───┼────╲─────────┘ hacia el plato (por el hueco de la pared delantera)
```

1. Atornilla el NEMA 17 a la placa de MDF (o al soporte P13 si lo imprimiste) con 4 tornillos M3 × 8, desde la derecha, con el cuello metido en el agujero de Ø23. El motor pesa casi 300 g: comprueba que la placa sigue bien pegada al estante y que la espuma de debajo amortigua.
2. Coloca el tubo del sinfín (Ø40 mm) en horizontal sobre el estante, a la izquierda de la placa, con su entrada superior justo debajo de la salida de 50 × 40 mm de la tolva y su salida inferior sobre el hueco de 36 × 26 del estante. Sujétalo con dos abrazaderas de cartón o bridas.
3. Une el eje del motor al sinfín (prisionero M3 sobre la cara plana del eje).
4. **Rampa:** suelta la cinta provisional y ajusta la rampa para que el pienso que cae por el hueco del estante resbale y salga por el hueco de la pared delantera sobre la parte trasera del plato, a unos 20 mm de la pared. Cuando esté bien, pégala con silicona.
5. Saca el cable del motor y el del reed por el agujero de Ø20 de la pared derecha y bájalos por fuera de la torre hasta el paso de cables de la base y el TMC2209.

## 7. Firmware

Carga **`env:fase6`** (código en [firmware/src/fase6/main.cpp](../../firmware/src/fase6/main.cpp)). Usa la calibración de la báscula de la fase 4.

| Comando | Qué hace |
| --- | --- |
| `v 10` | Gira 10 vueltas y calcula los gramos por vuelta |
| `d 20` | Dispensa 20 g |
| `s` | Invierte el sentido de giro (se guarda) |
| `r` | Prueba de ruido: motor girando 10 s mientras se lee la chapita |
| `t` | Tara |
| Botón RACIÓN | Dispensa 20 g |
| Botón SET | Tara |

Cómo dispensa: mide el peso inicial, gira media vuelta, espera 0,4 s, vuelve a pesar y repite; cuando faltan menos de 10 g baja a un cuarto de vuelta y por debajo de 4 g a un octavo. Si el peso no sube en 3 vueltas seguidas, retrocede media vuelta y reintenta; al tercer intento da **ATASCO**, LED rojo y tres pitidos.

## 8. Pruebas

1. **Sentido de giro:** llena la tolva con un poco de pienso y escribe `v 2`. Si el pienso no sale (o se va hacia el motor), escribe `s` y repite.
2. **Gramos por vuelta:** vacía el plato, tara (`t`) y escribe `v 10`. Repite tres veces y apunta el resultado. Suele estar entre 4 y 8 g por vuelta.
3. **Precisión:** escribe `d 20` diez veces, vaciando el plato y haciendo tara entre cada una. Apunta lo que marca la báscula al final de cada ración.
4. **Atasco:** tapa la salida de la rampa con la mano (o con cinta) y escribe `d 20`: debe intentarlo, retroceder y acabar en ATASCO.
5. **Tolva vacía:** con la tolva vacía, `d 20` también debe acabar en ATASCO (es el mismo síntoma: el peso no sube).
6. **Ruido en el lector:** escribe `r` y, mientras gira, acerca la chapita a la antena poco a poco. Apunta a qué distancia la lee con el motor en marcha y compárala con la de la fase 3. El firmware completo para el motor mientras lee, así que esto solo es para saber cuánto afecta.
7. **Reed:** abre y cierra la tapa de la tolva: la consola muestra `ABIERTA` y `CERRADA`.
8. **El gato:** con el gato cerca, dispensa unas raciones. Si se asusta, prueba a bajar la velocidad (`usPorPaso` en `include/sinfin.h`, por ejemplo a 900) y a aislar mejor el motor.

## 9. Comprobaciones

- [ ] Los gramos por vuelta se repiten (±10 %) en tres medidas.
- [ ] 9 de cada 10 raciones de 20 g quedan entre 17 y 23 g.
- [ ] El atasco se detecta siempre.
- [ ] La tolva vacía se detecta como atasco.
- [ ] El reed detecta la tapa de la tolva.
- [ ] El motor no se calienta tanto que no se pueda tocar después de 10 raciones.
- [ ] El gato no huye del comedero cuando dispensa.

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| El motor vibra pero no gira | Bobinas mal emparejadas: intercambia 1B con 2A |
| El motor no hace nada | EN no llega a GPIO27, falta VIO o VM, o VREF a 0 |
| Gira pero pierde pasos con pienso | VREF bajo (súbelo a 1,2 V) o velocidad alta (sube `usPorPaso`) |
| Silba o hace ruido agudo | Normal en parado con algunos drivers; el firmware desactiva el motor al terminar cada ración |
| Siempre se pasa de los gramos | Cae pienso después de parar: baja la tanda final o sube la espera de 400 ms en `include/dispensador.h` |
| Da ATASCO con pienso en la tolva | El pienso hace puente en la salida de la tolva: agranda la salida o alisa el forro |
| El TMC2209 quema al tacto | Normal que esté caliente; si no se puede tocar, baja VREF o ponle un disipador |
