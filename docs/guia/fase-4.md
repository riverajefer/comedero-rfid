# Fase 4. Báscula

[← Fase 3](fase-3.md) · [Índice](README.md) · [Fase 5 →](fase-5.md)

**Objetivo:** pesar lo que hay en el plato con ±2 g de precisión, que es lo que necesita el dispensado.

**Tiempo estimado:** una tarde.

## 1. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Celda de carga de barra 1 kg + módulo HX711 | 1 | 3,00 | Suelen venderse juntos |
| Tornillos M4 o M5 para la celda | 2 | 0,40 | Según los agujeros de tu celda (mídelos) |
| Tornillos M3 + tuercas (surtido) | lote | 4,00 | |
| Dos espaciadores de 5 mm (arandelas o tuercas) | 2 | — | |

## 2. Cómo va montada la celda

La celda trabaja en voladizo: un extremo fijo a la base y el otro sosteniendo la plataforma del plato. La flecha grabada en la celda indica el sentido de la fuerza: debe apuntar hacia abajo.

```
         plataforma del plato
    ════════════════════════════
                    ┃ espaciador
    ┏━━━━━━━━━━━━━━━┻━━━━━━━━━━━┓  ← celda (la flecha hacia abajo)
    ┗━━━━━━━┳━━━━━━━━━━━━━━━━━━━┛
            ┃ espaciador
    ════════════════  ← tabla de MDF pegada a la base
```

- Cada extremo se atornilla por **sus dos agujeros del mismo lado**: los del extremo fijo a la tabla, los del extremo libre a la plataforma.
- Los espaciadores dejan aire por encima y por debajo de la celda: la celda tiene que poder doblarse un poco en el centro.
- Nada puede tocar la plataforma salvo la celda.

## 3. Montaje mecánico

La tabla de MDF, su calza y la plataforma de Ø156 mm ya están hechas desde la [fase 2](fase-2.md). Para trabajar cómodo, tumba el comedero hacia atrás y saca el fondo con el velcro: la báscula se monta sobre él.

1. **Tabla de la celda:** el MDF va pegado sobre su calza en el fondo de la base, bajo el hueco del plato. El cartón solo se dobla y falsea la lectura; el MDF da un apoyo firme.
2. Atornilla el extremo fijo de la celda a la tabla, con un espaciador debajo, de modo que la celda quede centrada bajo el hueco (su centro a 95 mm del borde delantero y centrado de lado a lado).
3. **Plataforma del plato:** atornilla los dos discos pegados de la fase 2 al extremo libre de la celda, con un espaciador entre medias.
4. Vuelve a poner el fondo. La plataforma sube por el hueco de Ø160 mm y debe quedar a ras de la tapa de la base, con unos 2 mm de holgura alrededor. Si queda baja o alta, cambia el grosor de la calza bajo el MDF.
5. Mueve la plataforma con el dedo: debe bajar un poco y volver, sin rozar el borde del hueco ni el marco en U.
6. Comprueba que la antena sigue a la misma altura respecto al plato que en la fase 3.

## 4. Cableado

![Esquema de la báscula](../planos/fase-4-bascula.svg)

*Esquema: [fase-4-bascula.svg](../planos/fase-4-bascula.svg). Todos los planos en [docs/planos](../planos/README.md).*

Pon el HX711 en la protoboard B (zona de 3,3 V).

| Desde | Hasta |
| --- | --- |
| HX711 VCC | +3V3 |
| HX711 GND | GND |
| HX711 DT (DOUT) | GPIO32 |
| HX711 SCK (PD_SCK) | GPIO33 |
| Celda, cable rojo | HX711 E+ |
| Celda, cable negro | HX711 E− |
| Celda, cable blanco | HX711 A− |
| Celda, cable verde | HX711 A+ |

Los colores son los habituales, pero algunos fabricantes los cambian. Si al poner peso la lectura baja en vez de subir, intercambia A+ y A−.

Un 100 nF entre VCC y GND del HX711, cerca del módulo.

## 5. Firmware

> **Prueba mínima (opcional):** para probar solo la celda y el HX711 sobre la mesa, sin LEDs ni botones, carga antes **`env:prueba_bascula`** ([firmware/src/prueba_bascula/main.cpp](../../firmware/src/prueba_bascula/main.cpp)). Tiene los mismos comandos `t` y `c <gramos>`, más `r` (cuentas crudas) y `b` (borrar calibración), y guarda la calibración en el mismo sitio que la fase 4.

Carga **`env:fase4`** (código en [firmware/src/fase4/main.cpp](../../firmware/src/fase4/main.cpp)) y abre el monitor serie. Al arrancar hace la tara sola si es la primera vez; luego muestra el peso dos veces por segundo.

| Comando | Qué hace |
| --- | --- |
| `t` | Tara (con el plato vacío puesto) |
| `c 100` | Calibra con una masa conocida de 100 g puesta en el plato |
| `d` | Empieza o para la prueba de deriva |
| Botón SET | Tara |

La calibración y la tara se guardan en la memoria del ESP32: no se pierden al apagar y las usan las fases siguientes.

## 6. Calibración

1. Pon el plato vacío sobre la plataforma y espera a que la lectura se estabilice.
2. Escribe `t` y Enter. Debe marcar 0,0 g (±0,5).
3. Pon una masa conocida. Lo más fácil: un vaso con **100 ml de agua** medidos con una jeringa o una jarra medidora (100 ml = 100 g), o un paquete cerrado con el peso impreso. Tara antes el vaso vacío si usas agua.
4. Escribe `c 100` (o los gramos de tu masa) y Enter. Sale el factor guardado.
5. Quita la masa: debe volver a 0 g.

## 7. Comprobaciones

- [ ] Con el plato vacío marca 0 g (±1).
- [ ] Con la masa de calibración marca su peso (±1 g).
- [ ] Prueba con otras masas (un móvil, una taza con agua) pesadas antes en una báscula de cocina: diferencia ≤2 g hasta 500 g.
- [ ] Empuja el borde del plato hacia un lado y suelta: vuelve al mismo valor (±1 g). Si no, algo roza.
- [ ] Pon el plato con un peso en el centro y luego en el borde: la diferencia es ≤2 g.
- [ ] Prueba de deriva: escribe `d` y deja el plato quieto una hora. Cada minuto sale el mínimo y el máximo; al cabo de la hora la diferencia debe ser ≤2 g.
- [ ] Tras desenchufar y volver a enchufar, el peso sigue bien sin calibrar de nuevo.

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| `ERROR: el HX711 no responde` | VCC, DT o SCK mal conectados |
| La lectura salta de un valor a otro sin parar | Cables de la celda sueltos, o la celda sin espaciadores (tocando la tabla) |
| Al poner peso baja en vez de subir | A+ y A− intercambiados (o la flecha de la celda hacia arriba) |
| `La lectura casi no cambió` al calibrar | La celda no está recibiendo la carga: algo sostiene la plataforma |
| La lectura cambia mucho según dónde pongas el peso | La plataforma flexiona: añade otro disco de cartón o usa un disco de MDF |
| Deriva lenta durante la primera media hora | Normal mientras se calienta; espera 30 min después de enchufar y repite |
