# Fase 8. Tapa del plato

[← Fase 7](fase-7.md) · [Índice](README.md)

**Objetivo:** que el plato solo quede abierto para el gato autorizado. La tapa se retira hacia atrás al reconocerlo y cierra despacio cuando se va; si al cerrar detecta algo, vuelve a abrir.

**Tiempo estimado:** un fin de semana para la mecánica, y una o dos semanas de acostumbramiento del gato.

## 1. Decide la transmisión antes de comprar

En el diseño, la tapa lleva una cremallera impresa y el motor un piñón impreso de 32 dientes. Para el prototipo:

| Opción | Qué hace falta | Comentario |
| --- | --- | --- |
| **A. Imprimir el piñón y la tapa con cremallera (P06)** (recomendada) | Impresora o servicio de impresión; el PETG ya está comprado | Es el mecanismo final: lo que ajustes ahora sirve después |
| B. Hilo y carrete | Un carrete de cartón o plástico en el eje del motor, hilo de nailon y una polea o clavo liso al otro extremo | El hilo forma un lazo cerrado unido a la tapa por delante y por detrás, con dos o tres vueltas al carrete. Barato, pero hay que tensarlo bien |

El firmware sirve para las dos: mueve el motor hasta que pulsa un final de carrera.

**Sobre la fuerza:** el 28BYJ-48 tiene muy poco par. Con un piñón de 32 mm empuja con menos de 2 N, menos que el peso de un vaso de agua. Esa debilidad es parte de la seguridad: no conviene cambiarlo por un motor más fuerte.

## 2. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Motor 28BYJ-48 de 5 V | 1 | 2,50 | |
| Placa ULN2003 | 1 | 1,00 | Suele venir con el motor |
| Final de carrera KW12 con rodillo | 2 | 1,00 | |
| Transmisión según la opción elegida | 1 | por definir | |
| Lámina para la tapa: plástico corrugado, polipropileno de 2–3 mm o cartón paja doble plastificado | 1 | — | 150 × 160 mm |
| Perfil en U de aluminio o plástico de 10 mm, 2 tramos de 300 mm | 2 | — | Opcional; si no, guías de cartón |

## 3. Cableado

![Esquema de la tapa](../planos/fase-8-tapa.svg)

*Esquema: [fase-8-tapa.svg](../planos/fase-8-tapa.svg). Todos los planos en [docs/planos](../planos/README.md).*

| Desde | Hasta |
| --- | --- |
| ULN2003 IN1 | **GPIO13** |
| ULN2003 IN2 | **GPIO17** |
| ULN2003 IN3 | **GPIO14** |
| ULN2003 IN4 | **GPIO15** |
| ULN2003 + (5–12 V) | +5V, con un 470 µF cerca de la placa |
| ULN2003 − | GND |
| Conector del 28BYJ-48 | Conector blanco de la placa ULN2003 (solo entra en una posición) |

**Finales de carrera** (KW12: usa los terminales COM y NO, «normalmente abierto»):

| Final | COM | NO | Además |
| --- | --- | --- | --- |
| Tapa CERRADA | GND | **GPIO36** | 10k de GPIO36 a +3V3 y 100 nF de GPIO36 a GND |
| Tapa ABIERTA | GND | **GPIO5** | 10k de GPIO5 a +3V3 y 100 nF de GPIO5 a GND |

Pulsado, el GPIO lee 0 V. GPIO36 es solo de entrada y necesita la resistencia de 10k externa. GPIO5 tiene que estar en alto al arrancar, y la resistencia de 10k se encarga de eso.

Al arrancar el ESP32, GPIO14 saca un instante una señal: el motor de la tapa puede dar un pequeño tirón. Es normal.

## 4. Carcasa: tapa y guías

```
   vista superior
   ┌─────────── torre ───────────┐
   │      tapa abierta (dentro)  │ ← final ABIERTA al fondo
   ├──────┬───── ranura ───┬─────┤   pared delantera de la torre
   │guía  │                │ guía│
   │      │    ( plato )   │     │ ← la tapa cerrada cubre el plato
   │      │                │     │
   └──────┴── borde delantero ───┘ ← final CERRADA cerca del borde
```

1. **Guías:** cada guía va en dos tramos a la misma altura, porque la pared delantera de la torre las corta: uno de 172 mm pegado por dentro de cada pared del marco en U (desde el borde delantero hasta la torre) y otro de 126 mm pegado por dentro de cada pared lateral de la torre (desde la pared delantera hasta la trasera). Quedan separadas 156 mm entre fondos, a cada lado del plato. Pueden ser perfiles en U de 10 mm o canales de cartón doble (una tira de 30 mm doblada en U con una ranura interior de unos 4 mm de alto). Pégalas de modo que la tapa pase **3–5 mm por encima del borde del plato**.
2. **Hueco de la torre:** la tapa de 150 mm de ancho entra en la torre por el hueco de 164 × 30 mm que dejaste en la [fase 2](fase-2.md), por debajo de la rampa. Ajusta la altura de las guías si hace falta para que no roce ni el borde del hueco ni la rampa.
3. **Tapa:** recorta la lámina a 150 × 160 mm. Comprueba que se desliza por las guías sin holgura lateral pero sin agarrarse. Lija o enjabona los cantos si roza.
4. **Borde delantero blando:** pega una tira de espuma o burlete de 8 × 6 mm en el canto delantero de la tapa (en el diseño final es de TPU).
5. **Recorrido:** la tapa debe moverse 140 mm. Abierta, aún tapa unos 10 mm del borde trasero del plato; cerrada, llega hasta el borde delantero del marco.
6. **Motor:** fija el 28BYJ-48 en la pared delantera de la torre, por dentro y por encima del recorrido de la tapa, de forma que el piñón engrane con la cremallera (opción A) o que el carrete quede alineado con el hilo (opción B).
7. **Finales de carrera:** pega una leva (un taco de cartón de 10 mm) en la cara inferior de la tapa, y coloca los dos KW12 de modo que la leva pulse el rodillo de CERRADA justo cuando la tapa está cerrada, y el de ABIERTA cuando está abierta. Fíjalos con silicona y un poco de holgura para poder moverlos al ajustar.
8. **Cables:** el agujero de Ø20 queda por encima del estante, fuera de su alcance, así que haz otro de Ø10 en la pared derecha de la torre, justo por encima de las guías y cerca de la pared delantera. Saca por ahí los cables del motor y de los finales de carrera, sin que crucen el recorrido de la tapa, y bájalos por fuera hasta el paso de cables de la base.

## 5. Paso 1: prueba de la tapa sola

Carga **`env:fase8_tapa`** (código en [firmware/src/fase8_tapa/main.cpp](../../firmware/src/fase8_tapa/main.cpp)).

| Comando | Qué hace |
| --- | --- |
| `f` | Muestra el estado de los dos finales de carrera |
| `a` | Abre |
| `c` | Cierra (si el sensor de presencia detecta algo, para y vuelve a abrir) |
| `x 50` | 50 ciclos de abrir y cerrar seguidos |
| `s` | Invierte el sentido del motor (se guarda) |

1. **Finales:** escribe `f` y pulsa cada final con el dedo: deben cambiar de «libre» a «pulsado».
2. **Sentido:** pon la tapa a medio camino y escribe `a`. Si va hacia el lado de cerrar, desenchufa un momento el motor, vuelve a poner la tapa en el medio y escribe `s`.
3. **Tiempos:** `a` y `c` muestran lo que tardan. Abrir debería llevar 4–6 s y cerrar algo más (cierra más despacio a propósito). Si va muy lento o muy rápido, ajusta `usAbrir` y `usCerrar` en `include/tapa.h`.
4. **Obstáculo:** escribe `c` y mete la mano en el plato mientras cierra: debe pararse y volver a abrir. Si la tapa llega a tocar la mano, debe empujar muy poco.
5. **Resistencia:** escribe `x 50` y deja que haga los 50 ciclos. Al final debe decir `Fallos: 0 de 50`.

## 6. Paso 2: firmware completo con tapa

Carga **`env:fase8`**. Es el mismo firmware de la fase 7, con la tapa activada:

- Al arrancar, si la tapa no está cerrada, la cierra.
- Con una chapita autorizada, abre la tapa y luego dispensa lo pendiente.
- Con una chapita no autorizada, la tapa sigue cerrada.
- Cuando el gato se va (5 s sin presencia), cierra despacio. Si durante el cierre el sensor detecta al gato, para, vuelve a abrir y espera otra vez.
- La ración manual (botón o página) abre, sirve y cierra a los 2 s.
- Si la tapa no llega a un final de carrera, se registra `fallo_tapa`.

## 7. Acostumbrar al gato

Una tapa que se mueve puede asustarlo. Ve por etapas, unos días cada una:

1. **Tapa quitada:** que el gato vuelva a comer con normalidad con la nueva carcasa.
2. **Tapa siempre abierta:** pon la tapa en su sitio, abierta, con el firmware `fase7`. Se acostumbra a verla.
3. **Tapa que abre:** con `fase8`, quédate cerca las primeras veces. Pon algo de comida que le guste mucho.
4. **Normal:** cuando entre sin dudar, ya está.

Si en cualquier etapa deja de comer, vuelve a la anterior.

## 8. Comprobaciones

- [ ] 50 ciclos de abrir y cerrar sin ningún fallo.
- [ ] La tapa pasa sobre el plato sin rozarlo en todo el recorrido.
- [ ] Al cerrar con la mano en el plato, se para y vuelve a abrir.
- [ ] Una chapita no autorizada nunca abre la tapa.
- [ ] La tapa abre en cada visita del gato autorizado (prueba 10 visitas).
- [ ] Tras un corte de luz con la tapa abierta, al volver la cierra (sin nadie delante).
- [ ] El gato sigue comiendo con normalidad después de una semana.

**La fase está terminada** cuando todas las casillas están marcadas. Con esto, el prototipo está completo.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| El motor vibra pero no avanza | La tapa roza o se traba: comprueba que corre suelta a mano; o `usAbrir` demasiado bajo (súbelo a 1200) |
| `no llegó al final de carrera` | Final mal colocado (la leva no lo alcanza) o la transmisión patina |
| La tapa se para y reabre sin nadie delante | El rayo del sensor de presencia toca la tapa: súbelo o inclínalo menos (debe pasar por encima del borde del plato, ver fase 5) y reinicia sin nadie delante |
| La tapa se mueve al revés | Comando `s` en `fase8_tapa` (se guarda y lo usa también `fase8`) |
| Los LED de la placa ULN2003 no encienden | IN1–IN4 sin conectar o placa sin 5 V |
| El motor se calienta con la tapa quieta | No debería: el firmware apaga las bobinas al terminar. Revisa que cargaste la última versión |
