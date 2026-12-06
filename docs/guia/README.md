# Guía de montaje paso a paso

Esta guía desarrolla el [plan por fases](../fases.md) con el detalle necesario para montar cada fase sin tener que buscar nada más: qué comprar, cómo cablear la protoboard pin por pin, cómo armar la carcasa de cartón (fase 2), qué firmware cargar y qué comprobar antes de pasar a la siguiente.

| Fase | Guía | Firmware |
| --- | --- | --- |
| 1 | [Alimentación, ESP32 e interfaz](fase-1.md) | `fase1` |
| 2 | [Carcasa de cartón](fase-2.md) | — |
| 3 | [Lector RFID](fase-3.md) | `fase3` |
| 4 | [Báscula](fase-4.md) | `fase4` |
| 5 | [Presencia, nivel de tolva y hora](fase-5.md) | `fase5` |
| 6 | [Dispensado](fase-6.md) | `fase6` |
| 7 | [Wi-Fi, horario y registro](fase-7.md) | `fase7` |
| 8 | [Tapa del plato](fase-8.md) | `fase8_tapa` y `fase8` |

Cada fase se monta sobre la anterior: no desarmes nada al terminar una fase.

## Herramientas

- Multímetro (imprescindible desde la fase 1).
- Soldador de punta fina, estaño y malla desoldante: muchos módulos (HX711, VL53L0X, RDM6300, buck) vienen con los pines sueltos.
- Pelacables, alicate de corte y destornillador pequeño (para el potenciómetro del buck).
- Cúter, regla metálica, lápiz y base de corte para el cartón.
- Pistola de silicona caliente.
- Cable USB de datos (no solo de carga) para el ESP32.
- Un PC con VS Code.
- Opcional: osciloscopio, para medir el rizado del filtro del lector.

## Preparar el PC

1. Instala [VS Code](https://code.visualstudio.com/) y, dentro de VS Code, la extensión **PlatformIO IDE**.
2. Instala el driver USB del ESP32-DevKitC: es un chip CP2102N de Silicon Labs («CP210x USB to UART Bridge VCP Drivers»). En Linux y en macOS reciente no hace falta.
3. Clona el repositorio y abre **la carpeta `firmware/`** en VS Code (Archivo → Abrir carpeta). PlatformIO detecta el `platformio.ini`.
4. Para cargar una fase: en la barra inferior de PlatformIO elige el entorno (por ejemplo `env:fase1`), pulsa la flecha de **Upload** y luego el enchufe de **Serial Monitor** (115200 baudios).
   Desde una terminal es lo mismo: `pio run -e fase1 -t upload` y después `pio device monitor`.
5. La primera compilación descarga el compilador del ESP32 y las librerías, y tarda varios minutos.

Si la carga falla con «Failed to connect to ESP32», mantén pulsado el botón **BOOT** del ESP32 cuando aparezca «Connecting...» y suéltalo cuando empiece a escribir.

Los comandos de consola de cada fase se escriben en la línea de envío del monitor serie y se mandan con Enter.

## Cómo se usan las protoboards

El ESP32-DevKitC es demasiado ancho para una sola protoboard: si lo pones a caballo del canal central, uno de sus lados se queda sin huecos libres. Por eso se usan las dos protoboards juntas:

1. Despega el riel de alimentación inferior de la protoboard A y el superior de la protoboard B (tienen adhesivo; tira despacio). Guárdalos: sirven como rieles sueltos.
2. Pon el ESP32 con su fila de pines izquierda en la **fila j** de la protoboard A y la fila derecha en la **fila a** de la protoboard B. Las dos placas quedan separadas unos 15 mm, con el ESP32 haciendo de puente.
3. Cada pin del ESP32 tiene ahora 4 huecos libres en su tira (f–i en A, b–e en B) para cablear.
4. Con el USB hacia ti, los pines del ESP32-DevKitC V4 quedan así:
   - **Fila izquierda (protoboard A), de la antena al USB:** 3V3, EN, 36 (VP), 39 (VN), 34, 35, 32, 33, 25, 26, 27, 14, 12, GND, 13, D2, D3, CMD, 5V.
   - **Fila derecha (protoboard B), de la antena al USB:** GND, 23, 22, TX, RX, 21, GND, 19, 18, 5, 17, 16, 4, 0, 2, 15, D1, D0, CLK.
   - No uses D0–D3, CMD ni CLK (GPIO6–11): son de la memoria flash. Comprueba las serigrafías de tu placa por si algún clon cambia el orden.
5. Pega las dos protoboards a un rectángulo de cartón paja con su propio adhesivo, sin moverlas de esa posición. Ese cartón será la bandeja de electrónica.

- **Riel superior de A:** +5V (rojo) y GND (negro o azul).
- **Riel inferior de B:** +3V3 (naranja) y GND.
- Une los GND de los dos rieles con un cable corto: tiene que haber una sola tierra.
- En el extremo izquierdo de la protoboard A va la zona de potencia (buck y filtro del lector). Los módulos de 3,3 V (HX711, sensores, DS3231) van en la protoboard B.
- **Los 12 V no pasan por la protoboard.** Sus contactos aguantan alrededor de 1 A y el motor del dispensador puede pedir más. El riel de 12 V se hace con cable de 20 AWG y regletas de tornillo o empalmes tipo Wago.

Usa siempre los mismos colores: rojo +12V, naranja +5V, amarillo +3V3, negro GND, y otros colores para las señales. Etiqueta cada módulo con cinta de papel.

## Reglas de seguridad eléctrica

- **USB y VIN a la vez, nunca.** Espressif indica que el DevKitC se alimenta por una sola vía. Mientras el ESP32 esté conectado al PC por USB, quita el cable que va de +5V al pin **5V** del ESP32 y deja conectado el GND. El ESP32 se alimenta del USB y el resto de módulos de la fuente, con la tierra en común. Deja ese cable marcado con cinta roja para encontrarlo rápido.
- Ajusta el buck a 5,05 V **antes** de conectarle nada.
- Desconecta la fuente de 12 V antes de mover cables.
- No conectes ni desconectes el motor NEMA 17 con el TMC2209 alimentado: se quema el driver.
- Los condensadores electrolíticos tienen polaridad: la franja marca el negativo.

## Mapa de pines

![Señales del ESP32](../planos/general-senales.svg)

![Árbol de alimentación](../planos/general-alimentacion.svg)

Los esquemas detallados de cada fase están en [docs/planos](../planos/README.md) y dentro de cada fase de esta guía.

Es el mismo de [pines.md](../hardware/pines.md) y del firmware ([pines.h](../../firmware/include/pines.h)). Resumen por fase:

| Fase | GPIO que se ocupan |
| --- | --- |
| 1 | 23 (LEDs), 4 (zumbador), 34 (botón RACIÓN), 35 (botón SET) |
| 3 | 16 (RDM6300) |
| 4 | 32, 33 (HX711) |
| 5 | 21, 22 (I²C), 18, 19 (XSHUT) |
| 6 | 26, 25, 27 (TMC2209), 39 (reed de la tolva) |
| 8 | 13, 17, 14, 15 (ULN2003), 36, 5 (finales de carrera) |

## Medidas de la carcasa

La carcasa entera se arma en la [fase 2](fase-2.md), con planos de despiece a tamaño real y una vista 3D. Medidas generales:

- Base: 280 × 360 × 50 mm, con fondo desmontable donde van la electrónica y la báscula.
- Plato de cerámica Ø144 mm, sobre una plataforma de Ø156 que asoma por un hueco de Ø160 con su centro a 95 mm del borde delantero.
- Marco en U alrededor del plato: 182 mm de ancho, 174 de fondo y 80 de alto (30 por encima del borde del plato), con un borde delantero de 45 mm donde va la antena.
- Torre: 220 × 180 mm de planta y 370 mm de alto, con su cara delantera a 180 mm del borde delantero de la base y a ras por detrás.
- Dispensador de cereal de 2 L con rueda de paletas, sin su soporte: el recipiente apoya en un estante a 208 mm de la base y el NEMA 17 gira la rueda desde la derecha.
- Altura total, unos 435 mm.
