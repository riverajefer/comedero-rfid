# Fase 2. Carcasa de cartón

[← Fase 1](fase-1.md) · [Índice](README.md) · [Fase 3 →](fase-3.md)

**Objetivo:** armar de una vez toda la carcasa de cartón paja (base, marco en U, torre, estante del sinfín y tolva) con los huecos y soportes donde irán los módulos de las fases siguientes. Al terminar, cada fase solo tiene que meter su módulo en su sitio.

**Tiempo estimado:** un fin de semana: un día para trazar y cortar, otro para doblar, pegar y dejar secar.

Esta fase no lleva electrónica ni firmware. La tapa corrediza del plato no se arma aquí: va en la [fase 8](fase-8.md), aunque la torre ya deja preparado el hueco por donde pasará.

## 1. Compras

| Material | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| Cartón paja de 2 mm, pliego de 70 × 100 cm | 3 | 1,50 | Se usan unos 2; el tercero es para repetir piezas |
| Plato de cerámica Ø144 mm, 50 mm de alto | 1 | 8,00 | Sin borde metálico: el metal desafina la antena del lector. Hace falta ya para probar los huecos |
| Retal de MDF de 3–5 mm, 200 × 80 mm | 1 | — | Apoyo de la celda de carga |
| Retal de MDF de 3–5 mm, 100 × 80 mm | 1 | — | Placa del motor del sinfín |
| Barras de silicona caliente | lote | 1,50 | |
| Cinta doble faz | 1 | 1,00 | |
| Cinta de papel (de enmascarar) | 1 | 1,00 | Bisagra de la puerta y uniones provisionales |
| Velcro adhesivo, 4 trozos de 30 mm | 1 | 1,00 | Sujeta el fondo desmontable |
| Bolsa de congelación grande o lámina de PET | 1 | — | Forro de la tolva: el pienso tiene aceite y el cartón lo absorbe |

Herramientas: cúter con cuchilla nueva (y repuestos), regla metálica de 50 cm, escuadra, compás o un plato como plantilla, lápiz, base de corte, pistola de silicona y unas pinzas o clips para sujetar mientras seca.

## 2. Cómo es la carcasa

Toca cada pieza en la vista 3D para ver su nombre y sus medidas. El botón **Despiece** separa las piezas; **Armado** las junta en su sitio. Los grupos se pueden ocultar para ver lo que hay dentro. La tapa de la fase 8 viene oculta: actívala para ver dónde irá.

La vista 3D está en [docs/carcasa/visor-3d.html](../carcasa/visor-3d.html) (ábrela en el navegador) y dentro de la guía en el artefacto.

Medidas generales:

| Parte | Medidas (mm) | Dónde va |
| --- | --- | --- |
| Base | 240 × 300 × 50 de alto | Sobre la mesa. Dentro van la bandeja de electrónica y la báscula |
| Hueco del plato | Ø160, centro a 95 del borde delantero | Centrado de lado a lado |
| Marco en U | 182 de ancho, 174 de fondo, 80 de alto | Sobre la base, alrededor del plato. El borde delantero (45 de alto) lleva la antena |
| Torre | 180 × 130 de planta, 350 de alto | Sobre la base, con su cara delantera a 180 del borde delantero. Sobresale 10 por detrás |
| Hueco de la torre | 164 × 30, a 50 sobre la base | Por ahí cae el pienso al plato y pasará la tapa de la fase 8 |
| Estante del sinfín | 176 × 126, a 100 sobre la base | Dentro de la torre |
| Tolva | Boca 160 × 110, salida 50 × 40, 200 de alto | Colgada de dos travesaños en lo alto de la torre. Unos 1,7 L |
| Altura total | ≈ 415 | Con la tapa de la torre |

Los ejes de todas las medidas: de izquierda a derecha mirando el comedero de frente, de delante hacia atrás, y hacia arriba desde la mesa.

## 3. Planos de despiece

Todas las piezas a tamaño real en milímetros. Las líneas negras se cortan, las azules discontinuas se doblan y las cotas en rojo están en mm. Los SVG se pueden imprimir a escala 1:1 desde el navegador o un programa de dibujo y usarlos como plantilla.

![Despiece de la base](../carcasa/despiece-base.svg)

![Despiece de la torre](../carcasa/despiece-torre.svg)

![Despiece de la tolva](../carcasa/despiece-tolva.svg)

![Despiece del marco y piezas pequeñas](../carcasa/despiece-piezas.svg)

## 4. Cortar y doblar el cartón paja

1. **Traza todo antes de cortar**, con lápiz y escuadra, aprovechando los bordes rectos del pliego. Marca en cada pieza su código (B1, T5…) y una flecha hacia delante.
2. **Corta** con la regla metálica sujeta firme y varias pasadas suaves, sin intentar atravesar de una vez. Cambia la cuchilla en cuanto empiece a desgarrar.
3. **Los huecos redondos** (Ø160 de la base, Ø10 y Ø8 de los cables) se cortan por tramos cortos, girando el cartón y no el cúter.
4. **Para doblar**, marca la línea azul con el lomo del cúter o un bolígrafo sin tinta, contra la regla, y dobla sobre el borde de la mesa. En dobleces de 90° que tienen que quedar limpios (las esquinas de la torre), haz un medio corte por **fuera** del doblez.
5. **Las piezas «dobles»** se cortan dos veces y se pegan una sobre otra con la veta cruzada (una a lo largo y otra a lo ancho): así no se combean.
6. **Pega** con silicona caliente en cordones finos y aprieta 20 segundos. Para uniones largas, pega por tramos de 10 cm.
7. Refuerza cada esquina interior con una **esquinera**: una tira de 30 mm doblada en L a lo largo.

## 5. Montaje paso a paso

Los números de paso coinciden con los de las piezas en la vista 3D.

### Paso 1. Fondo de la base (B6)

1. Corta dos rectángulos de 236 × 296 mm y pégalos con la veta cruzada.
2. **El fondo no se pega a la base.** Se sujeta con cuatro trozos de velcro, uno en cada esquina, contra las esquineras de los faldones. Así, tumbando el comedero hacia atrás, se saca el fondo con toda la electrónica y la báscula encima para trabajar en la protoboard.

### Paso 2. Base (B1–B5)

1. Traza la cruz de la hoja «base»: el rectángulo central de 240 × 300 mm y cuatro alas de 48 mm. Recorta los cuatro cuadrados de 48 × 48 de las esquinas.
2. Corta en el centro el **hueco del plato de Ø160 mm**, con su centro a 95 mm del borde delantero y centrado de lado a lado.
3. Corta el **paso de cables** de 22 × 40 mm en el lado derecho, entre la torre y el borde de la base (a 214 mm del borde izquierdo y a 5 mm del trasero). Por ahí suben, por fuera de la torre, los cables de los sensores y del motor. No va dentro de la torre porque ahí, abajo, se moverá la tapa de la fase 8.
4. En el ala trasera corta la **ventana de 160 × 30 mm** (sale el USB del ESP32 y entra el aire) y el agujero de 12 × 12 mm del jack de 12 V.
5. Dobla las cuatro alas hacia abajo y pega las esquinas con cuatro esquineras de 30 × 48 mm por dentro.
6. Pega otras **cuatro esquineras como pilares** bajo la tapa, justo debajo de las cuatro esquinas de la torre (a 30 y 210 mm del borde izquierdo, y a 180 y 296 mm del delantero). Llegan hasta el fondo y cargan el peso de la torre y la tolva, que la tapa de 2 mm sola no aguanta.
7. Pega los velcros en la parte baja de las esquineras de las esquinas y encaja el fondo.

### Paso 3. Bandeja de electrónica y apoyo de la báscula (E1, E4, E6)

1. **Bandeja:** dos rectángulos de 230 × 125 mm pegados (doble). Si en la fase 1 ya pegaste las protoboards a un cartón, pega ese cartón encima de esta bandeja.
2. Pega la bandeja sobre el fondo, contra el borde trasero, con las protoboards a la izquierda: el ESP32 queda frente a la ventana del faldón trasero y el USB sale por ella. Los 12 V y el buck van a la derecha, cerca del jack.
3. **Apoyo de la celda:** pega el MDF de 200 × 80 mm sobre una calza de cartón (varias capas pegadas) de unos 13 mm, centrado bajo el hueco del plato, con su centro a 95 mm del borde delantero del fondo. La celda se atornilla en la fase 4: por ahora solo marca dónde irán sus dos tornillos.
4. **Plataforma del plato:** corta dos discos de Ø156 mm y pégalos con la veta cruzada. Guárdala para la fase 4.
5. Mete el fondo en la base y comprueba con el plato que el hueco queda centrado sobre el MDF.

### Paso 4. Marco en U (M1–M3)

El marco obliga al gato a comer de frente, con la chapita colgando justo sobre la antena.

1. Corta el **borde delantero** de 182 × 45 mm y las **dos paredes** de 174 × 80 mm.
2. Pega las paredes en la tapa de la base a cada lado del hueco del plato, a 29 mm de los bordes laterales de la base (quedan 182 mm entre sus caras exteriores), desde 6 mm del borde delantero hasta tocar la torre.
3. Pega el borde delantero entre los extremos de las paredes, a 6 mm del borde delantero de la base.
4. Refuerza las dos esquinas delanteras con esquineras de 30 × 45 mm por fuera, donde no estorban al gato.
5. Deja libre la cara interior del borde delantero: ahí irá la antena del lector en la fase 3, centrada y vertical. Haz ya un agujero de Ø6 en la tapa de la base, justo detrás del borde delantero, para su cable.

### Paso 5. Torre (T1–T4) y cuña del sensor de presencia (T8)

1. Traza la **tira de 635 × 365 mm** de la hoja «torre»: una pestaña de cierre de 15 mm y cuatro paredes de 180, 130, 180 y 130 mm, con pestañas de 15 mm abajo. Marca bien cuál es la pared delantera.
2. En la **pared delantera** corta el hueco de **164 × 30 mm a 50 mm del borde inferior** (sin contar la pestaña), centrado. Corta también el agujero de Ø8 para el cable del sensor de presencia, centrado y a 150 mm de la base.
3. En la **pared derecha** corta el agujero de **Ø20 para los cables**, a 120 mm de la base y a 20 mm del borde trasero: queda justo encima del estante, detrás del motor.
4. En la **pared trasera** corta la **puerta de servicio de 150 × 300 mm** por tres lados, dejando el lado de arriba sin cortar como bisagra. Marca ese lado con el lomo del cúter y refuérzalo con cinta de papel por dentro. Un trozo de velcro abajo la mantiene cerrada.
5. Haz un corte en V en cada doblez vertical de las pestañas de abajo, dobla las cuatro paredes y cierra el tubo pegando la pestaña de 15 mm por dentro. Pon cuatro esquineras de 30 × 350 mm por dentro.
6. Dobla las pestañas inferiores **hacia fuera** y pega la torre sobre la tapa de la base, con su cara delantera a 180 mm del borde delantero y centrada de lado a lado (30 mm a cada lado). La torre sobresale 10 mm por detrás de la base: es a propósito, para que quepa la tolva.
7. **Cuña del sensor:** dos triángulos de 40 × 15 mm unidos por un rectángulo de 25 × 42 mm. Pégala en la cara delantera de la torre, centrada y a **150 mm sobre la base** (unos 100 mm sobre el borde del plato), con la cara inclinada mirando hacia delante y un poco hacia abajo (unos 20°). El sensor se pega en la fase 5.

### Paso 6. Estante, travesaños, rampa y placa del motor (T5, T6, V4)

1. **Estante del sinfín:** dos piezas de 176 × 126 mm pegadas (doble), con un hueco de 36 × 26 mm a 30 mm de la pared izquierda y a 50 mm de la delantera: es la salida del sinfín, por donde cae el pienso a la rampa. Pega el estante dentro de la torre a **100 mm sobre la base**, apoyado en cuatro esquineras de 126 mm pegadas a las paredes laterales.
2. **Travesaños:** cuatro tiras de 176 × 20 mm, pegadas de dos en dos (dobles). Pega uno contra la pared delantera y otro contra la trasera, por dentro, con su borde de arriba a **345 mm de la base**. La tolva cuelga de ellos.
3. **Rampa:** una tira de 66 × 95 mm doblada en U (15 + 36 + 15 mm), forrada con cinta de embalar por dentro para que el pienso resbale. Va **por debajo del estante**: arranca bajo el hueco de 36 × 26 y baja hacia delante y a la derecha hasta asomar por el hueco de la pared delantera, sobre la mitad trasera del plato, a unos 20 mm por encima de su borde. La caída es de unos 20°, poca para el pienso: por eso va forrada con cinta lisa, y en la fase 6 se comprueba que no quede pienso en ella. Pégala provisionalmente con cinta: su posición final se ajusta en la fase 6 con el sinfín puesto.
4. **Placa del motor:** pega el MDF de 100 × 80 mm de pie sobre el estante, a 126 mm de la pared izquierda de la torre, mirando hacia los lados, con una tira de goma o espuma debajo. Hazle un agujero de Ø23 mm para el cuello del motor, centrado de delante a atrás y con su centro a 21 mm sobre el estante: es la altura del eje del sinfín. El NEMA 17 se atornilla por la derecha en la fase 6 y el tubo del sinfín (Ø40 mm) va por la izquierda, apoyado en el estante, hasta encima del hueco.

### Paso 7. Tolva (V1) y tapa de la torre (T7)

1. Corta los cuatro trapecios de la hoja «tolva»: delantero y trasero de 160 mm arriba, 50 mm abajo y 203 mm de alto, con una pestaña de 8 mm arriba; laterales de 110 mm arriba, 40 mm abajo y 207 mm de alto, con solapas de 10 mm a los lados.
2. Las aristas inclinadas de las cuatro piezas miden 210 mm: pega primero un lateral a la delantera, luego el otro lateral y por último la trasera. Sujeta con clips mientras seca.
3. **Fórrala por dentro** con la bolsa de congelación o el PET, pegada con doble faz por fuera de la boca, para que el pienso no toque el cartón.
4. Métela por arriba de la torre: sus pestañas de 8 mm se apoyan en los dos travesaños y la salida de 50 × 40 mm queda a unos 145 mm sobre la base, encima de donde irá la entrada del sinfín.
5. **Tapa de la torre:** un rectángulo de 214 × 164 mm del que salen faldones de 15 mm (encaja por fuera de la torre, de 184 × 134). Corta un agujero de Ø10 en el centro para el sensor de nivel (fase 5), y pega en una esquina, por dentro, el imán del reed (fase 6). No la pegues: se quita para rellenar la tolva.

## 6. Comprobaciones

- [ ] El fondo sale y entra con el velcro, sin tocar las patas de los pilares.
- [ ] La plataforma de Ø156 mm pasa por el hueco de la base con unos 2 mm de holgura alrededor.
- [ ] El plato queda centrado dentro del marco en U, con unos 17 mm libres a cada lado.
- [ ] El comedero no cojea sobre una mesa plana.
- [ ] Apretando la tapa de la base junto a la torre con la mano, no se hunde: los pilares cargan.
- [ ] La puerta trasera abre y deja meter la mano hasta el estante.
- [ ] La tolva cuelga recta y su salida queda por encima del estante, centrada de delante a atrás.
- [ ] La tapa de la torre entra y sale sin forzar.
- [ ] El cable USB del ESP32 llega desde la ventana trasera.
- [ ] El paso de cables de la base y el agujero de Ø20 de la torre quedan uno encima del otro, en el lado derecho.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| Los dobleces se rompen o se abren en grietas | El cartón está seco o la línea no estaba marcada: márcala más fuerte y dobla despacio, o haz un medio corte por fuera |
| La torre queda torcida | Las paredes no están a escuadra: comprueba con la escuadra antes de que seque y añade esquineras |
| La tapa de la base se hunde con el plato | Faltan los pilares bajo la torre, o la celda no está en su MDF: la báscula carga el plato, no la tapa |
| La tolva no encaja entre los travesaños | Quedaron muy juntos: entre sus caras debe haber unos 118 mm, más que los 110 de la boca de la tolva. Despégalos y vuelve a pegarlos contra las paredes |
| El pienso se queda pegado a las paredes de la tolva | Falta el forro, o tiene arrugas: alísalo |
| El cartón se ablanda | Humedad o grasa del pienso: forra mejor la tolva y deja el comedero lejos del agua del gato |
