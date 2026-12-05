# Fase 1. Alimentación, ESP32 e interfaz

[← Índice](README.md) · [Fase 2 →](fase-2.md)

**Objetivo:** rieles de 12 V, 5 V y 5 V filtrado estables, y el ESP32 funcionando con LEDs, zumbador y botones.

**Tiempo estimado:** una tarde.

## 1. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| ESP32-DevKitC V4 | 1 | 6,00 | Ya comprado |
| Fuente 12 V / 3 A, clavija 5,5 × 2,1 mm | 1 | 9,00 | Ya comprada |
| Jack DC hembra 5,5 × 2,1 mm (de panel o con bornes) | 1 | 0,50 | |
| Buck 12→5 V, ≥3 A (MP1584EN o LM2596) | 1 | 2,00 | El LM2596 es más grande pero más fácil de soldar |
| Fusible PTC 2 A (rearmable) | 1 | 0,20 | |
| Diodo Schottky 1N5822 | 1 | 0,20 | |
| Bobina 10 µH | 1 | 0,30 | Para el filtro del lector (fase 3), se monta ya |
| Condensadores: 470 µF/25 V ×2, 100 µF/25 V, 220 µF/10 V, 100 nF ×10 | lote | 2,00 | |
| Resistencias: 330 Ω, 1k ×2, 4,7k ×2, 10k ×7, 20k | lote | 1,50 | |
| Cable 20 AWG (rojo y negro), 22 AWG, termoencogible | lote | 4,00 | |
| Protoboard 830 puntos | 2 | 5,00 | |
| Cables jumper macho-macho y macho-hembra | kit | 3,00 | |
| LED WS2812B (en plaquita o tira) | 3 | 0,90 | |
| 74AHCT125 (DIP-14) | 1 | 0,50 | Tiene que ser AHCT, no AHC ni HC |
| Zumbador activo 5 V | 1 | 0,30 | «Activo»: suena solo con darle tensión |
| Transistor 2N2222 (TO-92) | 1 | 0,10 | |
| Pulsador 12 mm | 2 | 1,60 | |
| Regleta de tornillo o empalmes Wago de 3 vías | 2 | — | Para el riel de 12 V |

## 2. Riel de 12 V (fuera de la protoboard)

![Esquema de alimentación](../planos/fase-1-alimentacion.svg)

*Esquema: [fase-1-alimentacion.svg](../planos/fase-1-alimentacion.svg). Todos los planos en [docs/planos](../planos/README.md).*

```
Fuente ─► Jack J1 ─(+)─► PTC F1 ─► 1N5822 D1 ─► nodo +12V ─► regleta +12V
                                  ánodo  cátodo (franja)
            └──(−)───────────────────────────────────────────► regleta GND
                                         C1 470 µF/25 V entre +12V y GND
```

1. Suelda dos cables de 20 AWG (rojo y negro, unos 15 cm) al jack J1. El pin central es el positivo; compruébalo con el multímetro enchufando la fuente.
2. En el cable rojo, intercala el fusible PTC F1: córtalo, suelda una pata del PTC a cada extremo y cubre con termoencogible.
3. A continuación del PTC, suelda el diodo 1N5822 D1: el **ánodo** (sin franja) hacia el PTC y el **cátodo** (franja gris) hacia la salida. Termoencogible.
4. Lleva la salida del diodo a una regleta: esa es la regleta **+12V**. El cable negro va a otra regleta: **GND**.
5. Pon C1 (470 µF/25 V) entre las dos regletas: pata larga (+) en +12V, franja (−) en GND.
6. Desde la regleta +12V sale un cable rojo de 20 AWG a la entrada IN+ del buck, y desde GND un cable negro a IN−. En la fase 6 saldrá otro par hacia el TMC2209.

**Comprobación:** enchufa la fuente. Entre las regletas debe haber unos 11,6–11,8 V (12 V menos la caída del diodo). Desenchufa.

**Prueba de polaridad (opcional):** si tienes una fuente de banco, invierte la polaridad un instante: en la regleta no debe aparecer tensión negativa.

## 3. Buck a 5 V

1. Con el buck **sin nada conectado a la salida**, enchufa la fuente.
2. Mide OUT+ / OUT− y gira el potenciómetro (en el LM2596, normalmente en sentido antihorario baja la tensión) hasta leer **5,05 V**. Puede necesitar muchas vueltas.
3. Desenchufa. Si quieres, pon una gota de silicona sobre el potenciómetro para que no se mueva.
4. Lleva OUT+ al **riel superior + de la protoboard A** (+5V) y OUT− al riel − (GND), con cable de 22 AWG.
5. Pon un condensador de 470 µF entre +5V y GND cerca del buck (pata larga a +5V).

## 4. Filtro del lector (+5V_RF)

Se monta ahora para dejar la zona de potencia terminada; se usa en la fase 3.

```
+5V ─► bobina 10 µH ─► nodo +5V_RF ─┬─ 220 µF (+) ─ GND
                                    └─ 100 nF ───── GND
```

1. En la zona izquierda de la protoboard A, pon la bobina de 10 µH entre el riel +5V y una tira libre (por ejemplo la fila 3, columna a–e). Esa tira es **+5V_RF**.
2. En esa misma tira: el 220 µF (pata larga) y el 100 nF; sus otras patas a GND.
3. Marca la tira con cinta: «+5V_RF solo lector».

**Comprobación:** con la fuente enchufada, +5V_RF debe marcar lo mismo que +5V (5,0 V). Si tienes osciloscopio, el rizado debe quedar bajo 20 mV pico a pico.

## 5. ESP32 en las protoboards

Sigue la sección «Cómo se usan las protoboards» del [índice](README.md).

1. Coloca el ESP32 a caballo entre la fila j de A y la fila a de B.
2. Cable del pin **GND** del ESP32 al riel GND de A, y otro pin GND al riel GND de B.
3. Cable del pin **3V3** del ESP32 al riel **+** de la protoboard B: ese riel queda como **+3V3**.
4. Cable del pin **5V** del ESP32 al riel +5V de A, marcado con cinta roja. **Desconéctalo siempre que el USB esté enchufado.**
5. Une los GND de los dos rieles entre sí.

**Comprobación:** conecta solo el USB. El LED rojo del ESP32 se enciende y el riel +3V3 marca 3,3 V. Desconecta el USB, conecta el cable de 5V y enchufa la fuente: debe pasar lo mismo.

## 6. LEDs WS2812B con el 74AHCT125

![Esquema de LEDs, zumbador y botones](../planos/fase-1-interfaz.svg)

*Esquema: [fase-1-interfaz.svg](../planos/fase-1-interfaz.svg). Todos los planos en [docs/planos](../planos/README.md).*

El ESP32 saca 3,3 V y los WS2812B a 5 V esperan al menos 3,5 V en la señal. El 74AHCT125 sube la señal a 5 V.

Coloca el 74AHCT125 a caballo del canal central de la protoboard A, con la muesca hacia la izquierda.

| Pin del 74AHCT125 | Va a |
| --- | --- |
| 14 (VCC) | +5V |
| 7 (GND) | GND |
| 1 (1OE) | GND (habilita la puerta 1) |
| 2 (1A) | GPIO23 del ESP32 |
| 3 (1Y) | resistencia 330 Ω → DIN del primer LED |
| 4, 10, 13 (OE de las puertas sin usar) | +5V |
| 5, 9, 12 (entradas sin usar) | GND |

Más un condensador de 100 nF entre los pines 14 y 7, lo más cerca posible.

Los tres LED se encadenan: DOUT del primero → DIN del segundo, DOUT del segundo → DIN del tercero. Todos con +5V y GND. Si son LED sueltos sin plaquita, pon un 100 nF entre +5V y GND de cada uno.

## 7. Zumbador

| Desde | Hasta |
| --- | --- |
| GPIO4 | resistencia 1k → base del 2N2222 (pata del medio) |
| Emisor del 2N2222 | GND |
| Colector del 2N2222 | patita − del zumbador |
| Patita + del zumbador (la larga, o marcada con +) | +5V |

Mirando el 2N2222 por la cara plana con las patas hacia abajo, el orden suele ser emisor, base, colector (de izquierda a derecha). Confírmalo con la hoja de datos de tu modelo: algunos vienen al revés.

## 8. Botones

Los GPIO34 y 35 son solo de entrada y no tienen pull-up interno: hace falta una resistencia de 10k a 3V3.

| Botón | Una pata | Otra pata |
| --- | --- | --- |
| RACIÓN | GPIO34 y 10k a +3V3 | GND |
| SET | GPIO35 y 10k a +3V3 | GND |

Sin pulsar, el GPIO lee 3,3 V (alto); pulsado, 0 V (bajo).

## 9. Bandeja de cartón

En esta fase solo hace falta la **bandeja de electrónica**: el rectángulo de cartón paja donde pegaste las protoboards, con las regletas de 12 V y el buck fijados con cinta doble faz. Hazla de 230 × 125 mm: es la medida que cabe en la base. En la [fase 2](fase-2.md) se pega sobre el fondo desmontable de la base, al armar la carcasa.

## 10. Firmware

1. Desconecta el cable de 5V del ESP32 y conecta el USB.
2. En VS Code, entorno **`env:fase1`** → Upload → Serial Monitor.
3. El código está en [firmware/src/fase1/main.cpp](../../firmware/src/fase1/main.cpp).

Debes ver:

```
== Fase 1: prueba de interfaz ==
LEDs en rojo
LEDs en verde
LEDs en azul
LEDs en blanco
Pitido de prueba
Botón RACIÓN (GPIO34) al arrancar: suelto
Botón SET    (GPIO35) al arrancar: suelto
Pulsa los botones. Cada pulsación se cuenta una sola vez.
```

Después el LED del centro parpadea en amarillo una vez por segundo. Cada pulsación de RACIÓN escribe una línea y enciende el primer LED en verde; SET enciende el tercero en azul. Mantener un botón 3 s escribe «pulsación larga».

## 11. Comprobaciones

- [ ] +12V entre 11,5 y 12 V con la fuente enchufada.
- [ ] +5V en 5,05 V sin carga y por encima de 4,9 V con todo conectado.
- [ ] +5V_RF igual a +5V.
- [ ] +3V3 en 3,3 V.
- [ ] Los tres LED muestran rojo, verde, azul y blanco en el orden correcto.
- [ ] El zumbador suena.
- [ ] Cada pulsación de cada botón se cuenta una sola vez (diez pulsaciones = 10 en la consola).
- [ ] Desconecta el USB, conecta el cable de 5V y enchufa la fuente: el ESP32 arranca solo y repite la secuencia de LEDs.

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| El buck no baja de 12 V | Potenciómetro en el extremo: sigue girando; algunos necesitan más de 20 vueltas |
| Los LEDs no encienden o parpadean al azar | 74AHCT125 mal orientado, OE (pin 1) sin ir a GND, o falta GND común |
| Solo el primer LED funciona | DOUT del primero sin llegar al DIN del segundo |
| Los LEDs salen con los colores cambiados | Tus LED son RGB en vez de GRB: cambia `NEO_GRB` por `NEO_RGB` en `include/interfaz.h` |
| Un botón aparece «PULSADO» al arrancar | Falta la resistencia de 10k a 3V3 |
| El zumbador no suena | Transistor al revés o zumbador pasivo (necesitaría una señal PWM) |
| El ESP32 se reinicia al encender los LEDs en blanco | El buck no da corriente suficiente o hay mal contacto en +5V |
