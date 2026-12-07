# Fase 6. Dispensado

[← Fase 5](fase-5.md) · [Índice](README.md) · [Fase 7 →](fase-7.md)

**Objetivo:** servir una ración por gramos: el motor gira la rueda de paletas del dispensador de cereal en tandas cortas hasta que la báscula marca lo pedido, y si se atasca lo detecta y avisa.

**Tiempo estimado:** un fin de semana (lo que más lleva es la parte mecánica).

## 1. El dosificador: dispensador de cereal

En el diseño final el dosificador era un sinfín impreso (P11 y P12). Para el prototipo se usa un **dispensador de cereal de 2 L con rueda de paletas de goma** (el de perilla giratoria, ~10 USD), comprado en la [fase 2](fase-2.md): su recipiente hace de tolva y su rueda, de dosificador. El soporte negro no se usa; el recipiente apoya en el estante de la torre y el NEMA 17 gira el eje de la rueda en lugar de la perilla.

Cada vuelta de la rueda suelta varios compartimentos de pienso, así que los gramos por vuelta son muchos más que con el sinfín. El firmware no cambia: cuenta vueltas del motor y mira la báscula.

## 2. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Motor NEMA 17, 42 × 42 × 40 mm, 1,5 A, eje D de 5 mm | 1 | 9,00 | Con su cable de 4 hilos |
| Driver TMC2209 (módulo tipo StepStick) | 1 | 4,00 | |
| Reed switch + imán | 1 | 0,80 | Normalmente abierto |
| Condensador 100 µF/25 V | 1 | — | Ya en el lote |
| Epoxi de dos componentes (5 minutos) | 1 | 2,00 | Para el acople |
| Tornillos M3 × 8 | 4 | — | Del surtido; motor a la placa |
| Acople rígido de 5 mm a la medida del eje de la rueda | 1 | 2,00 | **Solo si** el eje de la rueda resulta redondo y no en cruz (ver el paso 6) |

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

## 6. Dispensador y motor en la torre

El recipiente, el estante, el aro, la placa del motor (aún suelta) y la rampa ya están en la torre desde la [fase 2](fase-2.md). Aquí se monta lo que se mueve. Trabaja por la puerta trasera de la torre.

```
   ┌──────────────────────┐  tapa de la torre (imán del reed)
   │   ┌──────────────┐   │  tapa del recipiente (sensor de nivel)
   │   │  recipiente  │   │
   │ ══╪══  2 L   ════╪══ │  aro de sujeción
   │   │              │   │
   │   └──┐        ┌──┘   │
   │ ═════╡ cuello ╞═════ │  estante (el hombro apoya aquí)
   │      │ rueda ─┼─▣─┃██│  acople · placa MDF · NEMA 17
   │      └──┬─────┘      │
   │         ╲ rampa      │
 ──┼──────────╲───────────┘ hacia el plato (hueco de la pared delantera)
```

### El acople

El eje del motor tiene que girar el eje de la rueda igual que lo hacía la perilla. **Comprueba primero cómo encaja la perilla:** sácala y mira el extremo del eje de la rueda. Los planos suponen que es un macho en cruz (o cuadrado) que entra en un hueco de la misma forma en la perilla.

- **Si es en cruz o cuadrado (lo previsto):** el acople es el cubo de la propia perilla.
  1. Corta las alas de la perilla con una sierra de arco o un disco, hasta dejar un cilindro de unos Ø18 × 20 mm alrededor del hueco del eje.
  2. Por el otro lado, centrado, taladra un agujero de Ø5 mm y unos 12 mm de hondo. Hazlo en pasos (Ø2, Ø3,5, Ø5) para que quede derecho.
  3. Pruébalo en seco: el cubo entra en el eje de la rueda por un lado y en el eje del motor por el otro.
  4. Pégalo al eje del motor con epoxi, con la cara plana del eje D llena de pegamento. No lo pegues a la rueda: así la rueda se sigue sacando para lavarla.
- **Si el eje es redondo:** compra un acople rígido de 5 mm a la medida del eje (aparece como «acople rígido 5 × N mm») y apriétalo con sus prisioneros, uno sobre la cara plana del eje del motor.
- **Si es de otra forma:** saca una foto y ajusta el acople; las medidas de la torre no cambian.

### Montaje

1. Atornilla el NEMA 17 a la placa de MDF con 4 tornillos M3 × 8, desde la derecha, con el cuello metido en el agujero de Ø23.
2. Mete el acople, ya pegado al motor, en el eje de la rueda. Con el motor colgando del eje, acerca la placa a la cara de abajo del estante y comprueba que el eje del motor queda en línea con el de la rueda (mira desde arriba y desde atrás).
3. **Ahora sí, pega la placa** al estante con silicona caliente, con una esquinera a cada lado para que no se doble. Pon un taco de espuma entre la cola del motor y la pared derecha: lo sujeta y amortigua la vibración.
4. Gira el motor a mano (sin corriente): la rueda debe girar suave, sin puntos duros. Si se frena en algún punto, el eje no está alineado: despega la placa, corrígela y vuelve a pegarla.
5. **Rampa:** suelta la cinta provisional y ajusta la rampa para que el pienso que cae de la cámara resbale y salga por el hueco de la pared delantera sobre la parte trasera del plato, a unos 20 mm de la pared. Cuando esté bien, pégala con silicona.
6. Saca el cable del motor por el agujero de Ø20 de la pared derecha, que queda detrás del motor, y bájalo por fuera de la torre hasta el paso de cables de la base y el TMC2209. El cable del reed baja por la esquina trasera derecha de la torre hasta el mismo agujero.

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

1. **Sentido de giro:** echa un poco de pienso en el recipiente y escribe `v 1`. La rueda suelta pienso girando en los dos sentidos, pero elige el que lo empuja hacia la rampa: si cae hacia atrás o se queda en el borde de la cámara, escribe `s` y repite.
2. **Gramos por vuelta:** vacía el plato, tara (`t`) y escribe `v 10`. Repite tres veces y apunta el resultado. Con la rueda de paletas serán bastantes gramos por vuelta (decenas, según el pienso y el número de paletas): por eso el firmware dispensa en fracciones de vuelta.
3. **Precisión:** escribe `d 20` diez veces, vaciando el plato y haciendo tara entre cada una. Apunta lo que marca la báscula al final de cada ración.
4. **Atasco:** tapa la salida de la rampa con la mano (o con cinta) y escribe `d 20`: debe intentarlo, retroceder y acabar en ATASCO.
5. **Recipiente vacío:** con el recipiente vacío, `d 20` también debe acabar en ATASCO (es el mismo síntoma: el peso no sube).
6. **Ruido en el lector:** escribe `r` y, mientras gira, acerca la chapita a la antena poco a poco. Apunta a qué distancia la lee con el motor en marcha y compárala con la de la fase 3. El firmware completo para el motor mientras lee, así que esto solo es para saber cuánto afecta.
7. **Reed:** quita y pon la tapa de la torre: la consola muestra `ABIERTA` y `CERRADA`.
8. **El gato:** con el gato cerca, dispensa unas raciones. Si se asusta, prueba a bajar la velocidad (`usPorPaso` en `include/sinfin.h`, por ejemplo a 900) y a aislar mejor el motor.

## 9. Comprobaciones

- [ ] Los gramos por vuelta se repiten (±10 %) en tres medidas.
- [ ] 9 de cada 10 raciones de 20 g quedan entre 17 y 23 g.
- [ ] El atasco se detecta siempre.
- [ ] El recipiente vacío se detecta como atasco.
- [ ] El reed detecta la tapa de la torre.
- [ ] El motor no se calienta tanto que no se pueda tocar después de 10 raciones.
- [ ] El gato no huye del comedero cuando dispensa.

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| El motor vibra pero no gira | Bobinas mal emparejadas: intercambia 1B con 2A |
| El motor no hace nada | EN no llega a GPIO27, falta VIO o VM, o VREF a 0 |
| Gira pero pierde pasos con pienso | Las paletas de goma rozan y piden fuerza: sube VREF a 1,2 V, baja la velocidad (sube `usPorPaso`) o revisa la alineación del acople |
| El acople patina en el eje del motor | Falta epoxi en la cara plana del eje D: límpialo y vuelve a pegarlo, o usa un acople rígido con prisionero |
| Silba o hace ruido agudo | Normal en parado con algunos drivers; el firmware desactiva el motor al terminar cada ración |
| Siempre se pasa de los gramos | Cada compartimento de la rueda suelta mucho: baja las tandas en `include/dispensador.h` (por ejemplo 0,25, 0,125 y 0,0625 vueltas) o sube la espera de 400 ms |
| Da ATASCO con pienso en el recipiente | El pienso hace puente sobre la rueda o se queda en la rampa: dale unos golpecitos al recipiente, revisa el sentido de giro y la inclinación de la rampa |
| El TMC2209 quema al tacto | Normal que esté caliente; si no se puede tocar, baja VREF o ponle un disipador |
