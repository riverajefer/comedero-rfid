# Fase 2. Carcasa de cartón

[← Fase 1](fase-1.md) · [Índice](README.md) · [Fase 3 →](fase-3.md)

**Objetivo:** armar de una vez toda la carcasa de cartón paja (base, marco en U y torre con el soporte del dispensador de cereal) con los huecos y soportes donde irán los módulos de las fases siguientes. Al terminar, cada fase solo tiene que meter su módulo en su sitio.

**Tiempo estimado:** un fin de semana: un día para trazar y cortar, otro para doblar, pegar y dejar secar.

Esta fase no lleva electrónica ni firmware. La tapa corrediza del plato no se arma aquí: va en la [fase 8](fase-8.md), aunque la torre ya deja preparado el hueco por donde pasará.

## 1. Compras

| Material | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Cartón paja de 2 mm, pliego de 70 × 100 cm | 3 | 1,50 | Se usan unos 2; el tercero es para repetir piezas |
| Plato de cerámica Ø144 mm, 50 mm de alto | 1 | 8,00 | Sin borde metálico: el metal desafina la antena del lector. Hace falta ya para probar los huecos |
| Retal de MDF de 3–5 mm, 200 × 80 mm | 1 | — | Apoyo de la celda de carga |
| Retal de MDF de 3–5 mm, 100 × 80 mm | 1 | — | Placa del motor del dispensador |
| Dispensador de cereal de 2 L con rueda de paletas de goma | 1 | 10,00 | Se compra ya: los agujeros del estante y del aro se cortan a su medida. Solo se usan el recipiente con su tapa y la rueda con su perilla; el soporte negro sobra |
| Barras de silicona caliente | lote | 1,50 | |
| Cinta doble faz | 1 | 1,00 | |
| Cinta de papel (de enmascarar) | 1 | 1,00 | Bisagra de la puerta y uniones provisionales |
| Velcro adhesivo, 4 trozos de 30 mm | 1 | 1,00 | Sujeta el fondo desmontable |

Herramientas: cúter con cuchilla nueva (y repuestos), regla metálica de 50 cm, escuadra, compás o un plato como plantilla, lápiz, base de corte, pistola de silicona y unas pinzas o clips para sujetar mientras seca.

## 2. Cómo es la carcasa

Toca cada pieza en la vista 3D para ver su nombre y sus medidas. El botón **Despiece** separa las piezas; **Armado** las junta en su sitio. Los grupos se pueden ocultar para ver lo que hay dentro. La tapa de la fase 8 viene oculta: actívala para ver dónde irá.

La vista 3D está en [docs/carcasa/visor-3d.html](../carcasa/visor-3d.html) (ábrela en el navegador) y dentro de la guía en el artefacto.

Medidas generales:

| Parte | Medidas (mm) | Dónde va |
| --- | --- | --- |
| Base | 280 × 360 × 50 de alto | Sobre la mesa. Dentro van la bandeja de electrónica y la báscula |
| Hueco del plato | Ø160, centro a 95 del borde delantero | Centrado de lado a lado |
| Marco en U | 182 de ancho, 174 de fondo, 80 de alto | Sobre la base, alrededor del plato, a 49 de cada lado. El borde delantero (45 de alto) lleva la antena |
| Torre | 220 × 180 de planta, 370 de alto | Sobre la base, con su cara delantera a 180 del borde delantero, a 30 de cada lado y a ras por detrás |
| Hueco de la torre | 164 × 30, a 50 sobre la base | Por ahí cae el pienso al plato y pasará la tapa de la fase 8 |
| Estante del dispensador | 216 × 176, cara de arriba a 208 sobre la base | Dentro de la torre. Agujero de Ø104 donde apoya el recipiente por el hombro, como en el aro de su soporte |
| Aro de sujeción | 216 × 176, a 293 sobre la base | Agujero de Ø156 que mantiene derecho el recipiente |
| Dispensador | Recipiente de 2 L, Ø160 de tapa, unos 216 de alto | Eje de la rueda a 164 sobre la base, mirando a la derecha; motor a su derecha, bajo el estante |
| Altura total | ≈ 435 | Con la tapa de la torre |

> **Medidas del dispensador por verificar.** Las del recipiente salen de las fotos del vendedor (16,7 × 15 × 28,3 cm con su soporte). Cuando llegue, mide el diámetro del cuello justo debajo del hombro (donde apoyaba en el aro), el del cuerpo, y la distancia del hombro al eje de la rueda y al fondo de la cámara. Si cambian, corrígelas en `tools/carcasa/modelo.py` y vuelve a generar los planos con `python3 tools/carcasa/exportar.py`.

Los ejes de todas las medidas: de izquierda a derecha mirando el comedero de frente, de delante hacia atrás, y hacia arriba desde la mesa.

## 3. Planos de despiece

Todas las piezas a tamaño real en milímetros. Las líneas negras se cortan, las azules discontinuas se doblan y las cotas en rojo están en mm. Los SVG se pueden imprimir a escala 1:1 desde el navegador o un programa de dibujo y usarlos como plantilla.

![Despiece de la base](../carcasa/despiece-base.svg)

![Despiece de la torre](../carcasa/despiece-torre.svg)

![Despiece del soporte del dispensador](../carcasa/despiece-dispensador.svg)

![Despiece del marco y piezas pequeñas](../carcasa/despiece-piezas.svg)

## 4. Cortar y doblar el cartón paja

1. **Traza todo antes de cortar**, con lápiz y escuadra, aprovechando los bordes rectos del pliego. Marca en cada pieza su código (B1, T5…) y una flecha hacia delante.
2. **Corta** con la regla metálica sujeta firme y varias pasadas suaves, sin intentar atravesar de una vez. Cambia la cuchilla en cuanto empiece a desgarrar.
3. **Los huecos redondos** (Ø160 de la base, los del estante y el aro, y los de los cables) se cortan por tramos cortos, girando el cartón y no el cúter.
4. **Para doblar**, marca la línea azul con el lomo del cúter o un bolígrafo sin tinta, contra la regla, y dobla sobre el borde de la mesa. En dobleces de 90° que tienen que quedar limpios (las esquinas de la torre), haz un medio corte por **fuera** del doblez.
5. **Las piezas «dobles»** se cortan dos veces y se pegan una sobre otra con la veta cruzada (una a lo largo y otra a lo ancho): así no se combean.
6. **Pega** con silicona caliente en cordones finos y aprieta 20 segundos. Para uniones largas, pega por tramos de 10 cm.
7. Refuerza cada esquina interior con una **esquinera**: una tira de 30 mm doblada en L a lo largo.

## 5. Montaje paso a paso

Los números de paso coinciden con los de las piezas en la vista 3D.

### Paso 1. Fondo de la base (B6)

1. Corta dos rectángulos de 276 × 356 mm y pégalos con la veta cruzada.
2. **El fondo no se pega a la base.** Se sujeta con cuatro trozos de velcro, uno en cada esquina, contra las esquineras de los faldones. Así, tumbando el comedero hacia atrás, se saca el fondo con toda la electrónica y la báscula encima para trabajar en la protoboard.

### Paso 2. Base (B1–B5)

1. Traza la cruz de la hoja «base»: el rectángulo central de 280 × 360 mm y cuatro alas de 48 mm. Recorta los cuatro cuadrados de 48 × 48 de las esquinas.
2. Corta en el centro el **hueco del plato de Ø160 mm**, con su centro a 95 mm del borde delantero y centrado de lado a lado.
3. Corta el **paso de cables** de 22 × 40 mm en el lado derecho, entre la torre y el borde de la base (a 254 mm del borde izquierdo y a 10 mm del trasero). Por ahí suben, por fuera de la torre, los cables de los sensores y del motor. No va dentro de la torre porque ahí, abajo, se moverá la tapa de la fase 8.
4. En el ala trasera corta la **ventana de 160 × 30 mm** (sale el USB del ESP32 y entra el aire) y el agujero de 12 × 12 mm del jack de 12 V.
5. Dobla las cuatro alas hacia abajo y pega las esquinas con cuatro esquineras de 30 × 48 mm por dentro.
6. Pega otras **cuatro esquineras como pilares** bajo la tapa, justo debajo de las cuatro esquinas de la torre (a 30 y 250 mm del borde izquierdo, y a 180 y 360 mm del delantero). Llegan hasta el fondo y cargan el peso de la torre y del dispensador lleno (más de 1,5 kg), que la tapa de 2 mm sola no aguanta.
7. Pega los velcros en la parte baja de las esquineras de las esquinas y encaja el fondo.

### Paso 3. Bandeja de electrónica y apoyo de la báscula (E1, E4, E6)

1. **Bandeja:** dos rectángulos de 230 × 125 mm pegados (doble). Si en la fase 1 ya pegaste las protoboards a un cartón, pega ese cartón encima de esta bandeja.
2. Pega la bandeja sobre el fondo, centrada de lado a lado y a unos 20 mm del borde trasero (detrás quedan los pilares de la torre), con las protoboards a la izquierda: el ESP32 queda frente a la ventana del faldón trasero y el USB sale por ella. Los 12 V y el buck van a la derecha, cerca del jack.
3. **Apoyo de la celda:** pega el MDF de 200 × 80 mm sobre una calza de cartón (varias capas pegadas) de unos 13 mm, centrado bajo el hueco del plato, con su centro a 95 mm del borde delantero del fondo y centrado de lado a lado. La celda se atornilla en la fase 4: por ahora solo marca dónde irán sus dos tornillos.
4. **Plataforma del plato:** corta dos discos de Ø156 mm y pégalos con la veta cruzada. Guárdala para la fase 4.
5. Mete el fondo en la base y comprueba con el plato que el hueco queda centrado sobre el MDF.

### Paso 4. Marco en U (M1–M3)

El marco obliga al gato a comer de frente, con la chapita colgando justo sobre la antena.

1. Corta el **borde delantero** de 182 × 45 mm y las **dos paredes** de 174 × 80 mm.
2. Pega las paredes en la tapa de la base a cada lado del hueco del plato, a 49 mm de los bordes laterales de la base (quedan 182 mm entre sus caras exteriores), desde 6 mm del borde delantero hasta tocar la torre.
3. Pega el borde delantero entre los extremos de las paredes, a 6 mm del borde delantero de la base.
4. Refuerza las dos esquinas delanteras con esquineras de 30 × 45 mm por fuera, donde no estorban al gato.
5. Deja libre la cara interior del borde delantero: ahí irá la antena del lector en la fase 3, centrada y vertical. Haz ya un agujero de Ø6 en la tapa de la base, justo detrás del borde delantero, para su cable.

### Paso 5. Torre (T1–T4) y cuña del sensor de presencia (T8)

1. Traza la **tira de 815 × 385 mm** de la hoja «torre»: una pestaña de cierre de 15 mm y cuatro paredes de 220, 180, 220 y 180 mm, con pestañas de 15 mm abajo. Marca bien cuál es la pared delantera.
2. En la **pared delantera** corta el hueco de **164 × 30 mm a 50 mm del borde inferior** (sin contar la pestaña), centrado. Corta también el agujero de Ø8 para el cable del sensor de presencia, centrado y a 150 mm de la base.
3. En la **pared derecha** corta el agujero de **Ø20 para los cables**, a 170 mm de la base y a 20 mm del borde trasero: queda detrás del motor, bajo el estante. Marca también en las dos paredes laterales, por dentro, las líneas de apoyo del estante (208 mm) y del aro (293 mm).
4. En la **pared trasera** corta la **puerta de servicio de 170 × 300 mm** por tres lados, dejando el lado de arriba sin cortar como bisagra. Marca ese lado con el lomo del cúter y refuérzalo con cinta de papel por dentro. Un trozo de velcro abajo la mantiene cerrada.
5. Haz un corte en V en cada doblez vertical de las pestañas de abajo, dobla las cuatro paredes y cierra el tubo pegando la pestaña de 15 mm por dentro. Pon cuatro esquineras de 30 × 370 mm por dentro.
6. Dobla las pestañas inferiores **hacia fuera** y pega la torre sobre la tapa de la base, con su cara delantera a 180 mm del borde delantero y centrada de lado a lado (30 mm a cada lado). Por detrás queda a ras del borde trasero de la base.
7. **Cuña del sensor:** dos triángulos de 40 × 15 mm unidos por un rectángulo de 25 × 42 mm. Pégala en la cara delantera de la torre, centrada y a **150 mm sobre la base** (unos 100 mm sobre el borde del plato), con la cara inclinada mirando hacia delante y un poco hacia abajo (unos 20°). El sensor se pega en la fase 5.

### Paso 6. Estante del dispensador, placa del motor y rampa (T5, V6, V4)

Antes de cortar, saca el recipiente del soporte negro y mide el cuello justo debajo del hombro (la parte que entraba en el aro). Los planos suponen Ø100: si mide otra cosa, el agujero del estante es esa medida más 4 mm.

1. **Estante:** dos piezas de 216 × 176 mm pegadas (doble), con un agujero de **Ø104 mm** con su centro a 88 mm de la pared izquierda y a 88 mm de la delantera. Pruébalo con el recipiente: el cuello pasa y el hombro apoya en todo el borde sin bailar.
2. Pega cuatro esquineras de apoyo (dos de 176 y dos de 216 mm) por dentro de la torre, con su cara de arriba en la línea de **208 mm**, y pega encima el estante. Aguanta el dispensador lleno: no te saltes las esquineras.
3. **Placa del motor:** el MDF de 100 × 80 mm con un agujero de **Ø23 mm** centrado de delante a atrás y con su centro a **40 mm del borde de arriba**, y cuatro agujeros de Ø3,4 en cuadrado de 31 mm alrededor. Va colgada **bajo el estante**, de pie y mirando hacia los lados, a unos **80 mm a la derecha del centro del agujero** del estante. No la pegues todavía: se pega en la fase 6 con el motor ya unido a la rueda, para que queden alineados.
4. **Rampa:** una tira de 86 × 115 mm doblada en U (15 + 56 + 15 mm), forrada con cinta de embalar por dentro para que el pienso resbale. Arranca justo debajo de la salida de la cámara de la rueda y baja hacia delante hasta asomar por el hueco de la pared delantera, sobre la mitad trasera del plato, a unos 20 mm por encima de su borde. La caída es de unos **30°**, más que la del sinfín. Pégala provisionalmente con cinta: su posición final se ajusta en la fase 6 con el dispensador puesto.

### Paso 7. Aro de sujeción (T6), dispensador y tapa de la torre (T7)

1. **Aro de sujeción:** dos piezas de 216 × 176 mm pegadas (doble), con un agujero del diámetro del cuerpo del recipiente más 4 mm (los planos suponen **Ø156**), en el mismo sitio que el del estante: a 88 mm de la pared izquierda y de la delantera. Pégalo sobre cuatro esquineras con su cara de arriba en la línea de **293 mm**. Solo evita que el recipiente se ladee; el peso lo carga el estante.
2. **Prepara el dispensador:** quita el recipiente del soporte negro y saca la rueda de paletas con su perilla. Guarda el soporte: no se usa, pero su aro sirve de plantilla si dudas del diámetro.
3. Mete el recipiente por arriba de la torre, a través del aro, hasta que el hombro apoye en el estante. Gíralo para que el eje de la rueda mire a la **derecha**, hacia donde irá el motor, y vuelve a meter la rueda. La salida de la cámara debe caer sobre el arranque de la rampa.
4. **Tapa de la torre:** un rectángulo de 254 × 214 mm del que salen faldones de 15 mm (encaja por fuera de la torre, de 224 × 184). Ya no lleva agujero: el sensor de nivel de la fase 5 va en la tapa del recipiente. Pega por dentro, en la esquina trasera derecha, el imán del reed (fase 6). No la pegues: se quita para rellenar el recipiente.

## 6. Comprobaciones

- [ ] El fondo sale y entra con el velcro, sin tocar las patas de los pilares.
- [ ] La plataforma de Ø156 mm pasa por el hueco de la base con unos 2 mm de holgura alrededor.
- [ ] El plato queda centrado dentro del marco en U, con unos 17 mm libres a cada lado.
- [ ] El comedero no cojea sobre una mesa plana.
- [ ] Apretando la tapa de la base junto a la torre con la mano, no se hunde: los pilares cargan.
- [ ] La puerta trasera abre y deja meter la mano por debajo del estante, hasta el eje de la rueda.
- [ ] El recipiente apoya en el estante por el hombro, queda derecho dentro del aro y sale tirando hacia arriba sin forzar.
- [ ] Entre la cámara de la rueda y la pared derecha hay unos 125 mm libres para el acople, la placa y el motor.
- [ ] La tapa de la torre entra y sale sin forzar.
- [ ] El cable USB del ESP32 llega desde la ventana trasera.
- [ ] El paso de cables de la base y el agujero de Ø20 de la torre quedan uno encima del otro, en el lado derecho.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| Los dobleces se rompen o se abren en grietas | El cartón está seco o la línea no estaba marcada: márcala más fuerte y dobla despacio, o haz un medio corte por fuera |
| La torre queda torcida | Las paredes no están a escuadra: comprueba con la escuadra antes de que seque y añade esquineras |
| La tapa de la base se hunde con el plato | Faltan los pilares bajo la torre, o la celda no está en su MDF: la báscula carga el plato, no la tapa |
| El recipiente baila o se ladea | El agujero del estante quedó grande: pega por debajo un anillo de cartón o de goma EVA que lo ajuste, y comprueba que el aro está a 293 mm |
| El estante se combea con el recipiente lleno | Faltan esquineras de apoyo o el estante no es doble |
| El motor no cabe a la derecha | El recipiente quedó muy a la derecha: el agujero se puede correr hacia la izquierda hasta dejar 4 mm entre la tapa del recipiente y la pared |
| El cartón se ablanda | Humedad o grasa del pienso cerca de la rampa: fórrala mejor y deja el comedero lejos del agua del gato |
