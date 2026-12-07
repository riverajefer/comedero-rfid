# Plan por fases del prototipo

El prototipo se monta por partes que se pueden probar solas, de la alimentación hacia fuera. Cada fase deja algo funcionando y solo pide comprar lo que usa. La carcasa es de cartón paja y se arma entera en la fase 2, con los huecos y soportes de todo lo que viene después; la electrónica va en protoboard, y cada fase suma su módulo y su firmware.

La apertura de la tapa del plato va al final, por decisión de Jefferson. Hasta entonces el plato queda abierto y el comedero funciona como dosificador con báscula y lector.

Las mejoras aplazadas (seguridad avanzada de la tapa, lector de microchip de 134,2 kHz, UPS, etc.) no entran en este plan.

## Resumen

| Fase | Qué queda funcionando | Por comprar (USD aprox.) |
| --- | --- | --- |
| 1. Alimentación, ESP32 e interfaz | Rieles de 12 V, 5 V y 5 V filtrado; ESP32 con LEDs, zumbador y botones | 22,10 |
| 2. Carcasa de cartón | Base, marco en U y torre con el soporte del dispensador de cereal, con planos de despiece y vista 3D | 24,00 |
| 3. Lector RFID | Reconoce la chapita del collar en el marco de cartón | 9,00 |
| 4. Báscula | Pesa el plato con tara y calibración | 7,40 |
| 5. Presencia, nivel y hora | Detecta al gato, mide la tolva y guarda la hora | 6,00 (+2 con el DS3231) |
| 6. Dispensado | Sirve una ración por gramos con la rueda del dispensador | 15,80 |
| 7. Wi-Fi, horario y registro | Ciclo completo sin tapa, con horario y registro | 0 |
| 8. Tapa del plato | La tapa abre al reconocer al gato y cierra cuando se va | 4,50 + sustituto del piñón y la cremallera |

Total pendiente: unos 89 USD (≈ 293.000 COP a 3.300), más el sustituto del piñón y la cremallera. Ya están comprados el ESP32, la fuente de 12 V y el filamento (este último queda para la versión final). Los precios salen de la [lista de materiales](https://claude.ai/artifact/CPHYAg62PfhBJB1cc5xMZk).

El detalle de cada fase (cableado pin por pin, carcasa de cartón, firmware y comprobaciones) está en la [guía paso a paso](guia/README.md). El firmware es un proyecto PlatformIO con un entorno por fase, en [firmware/](../firmware/).

---

## Fase 1. Alimentación, ESP32 e interfaz

**Objetivo.** Tener los rieles de alimentación estables y el ESP32 respondiendo, con LEDs, zumbador y botones para ver el estado en las fases siguientes.

**Componentes**

| Componente | Cant. | USD | Estado |
| --- | --- | --- | --- |
| ESP32-DevKitC V4 | 1 | 6,00 | Comprado |
| Fuente 12 V / 3 A | 1 | 9,00 | Comprado |
| Jack DC 5,5 × 2,1 mm | 1 | 0,50 | |
| Buck 12→5 V, ≥3 A | 1 | 2,00 | |
| Fusible PTC 2 A | 1 | 0,20 | |
| Diodo Schottky 1N5822 | 1 | 0,20 | |
| Bobina 10 µH (filtro del lector) | 1 | 0,30 | |
| Condensadores (lote) | — | 2,00 | |
| Resistencias (lote) | — | 1,50 | |
| Cable 22/20 AWG, termoencogible, Dupont | — | 4,00 | |
| Protoboard 830 puntos | 2 | 5,00 | |
| Cables jumper (kit) | — | 3,00 | |
| LED WS2812B | 3 | 0,90 | |
| 74AHCT125 | 1 | 0,50 | |
| Zumbador 5 V + transistor 2N2222 | 1 + 1 | 0,40 | |
| Pulsador 12 mm | 2 | 1,60 | |

**Montaje.** Rieles según [conexiones.md](hardware/conexiones.md): +12V por J1 → F1 → D1 → C1, buck a +5V, filtro LC a +5V_RF. Una protoboard para potencia (12 V, buck, filtro) y otra para el ESP32. GND en estrella. Los botones van a GPIO34 y GPIO35 con pull-up de 10k externo; los LEDs a GPIO23 a través del 74AHCT125; el zumbador a GPIO4.

**Cómo probarla**
1. Sin nada conectado a la salida, ajusta el buck a 5,05 V.
2. Mide +5V_RF después del filtro: rizado bajo 20 mV pico a pico si tienes osciloscopio; si no, que dé lo mismo que +5V con el multímetro.
3. Invierte la polaridad de la fuente un instante: el diodo debe impedir que llegue tensión.
4. Conecta el ESP32 por VIN y carga un programa de prueba: LEDs en rojo, verde y azul, un pitido corto y el estado de cada botón por consola serie.

**Terminada cuando** el ESP32 arranca alimentado solo por la fuente de 12 V (sin USB), los tres LEDs cambian de color, el zumbador suena y los dos botones se leen sin rebotes falsos.

---

## Fase 2. Carcasa de cartón

**Objetivo.** Armar de una vez toda la carcasa de cartón paja, con los huecos y soportes de los módulos de las fases siguientes, para no tener que rehacerla por trozos.

**Componentes**

| Componente | Cant. | USD |
| --- | --- | --- |
| Cartón paja de 2 mm (pliegos de 70 × 100 cm) | 3 | 1,50 |
| Plato de cerámica Ø144 mm, sin borde metálico | 1 | 8,00 |
| Retales de MDF de 3–5 mm (200 × 80 y 100 × 80 mm) | 2 | — |
| Dispensador de cereal de 2 L con rueda de paletas de goma | 1 | 10,00 |
| Silicona caliente | — | 1,50 |
| Cinta doble faz | 1 | 1,00 |
| Cinta de papel | 1 | 1,00 |
| Velcro adhesivo | 1 | 1,00 |

**Montaje.** Base de 280 × 360 × 50 mm de una pieza en cruz, con el hueco de Ø160 para la plataforma del plato (centro a 95 mm del borde delantero) y fondo desmontable con velcro, que lleva la bandeja de electrónica y el MDF de la celda. Marco en U de 182 × 174 × 80 mm alrededor del plato. Torre de 220 × 180 × 370 mm de una sola tira doblada, con el hueco de 164 × 30 mm para la rampa y la tapa, la cuña del sensor de presencia y una puerta trasera de servicio. Dentro va el dispensador de cereal de 2 L sin su soporte: el recipiente apoya por el hombro en un estante doble con un agujero (a 208 mm de la base) y un aro más arriba lo mantiene derecho; bajo el estante cuelgan la placa del motor y una rampa de unos 30°. Las medidas del recipiente salen de las fotos del vendedor y se verifican antes de cortar. Los cables suben por fuera de la torre, por el lado derecho.

Los planos de despiece y la vista 3D están en [docs/carcasa/](carcasa/), generados desde [tools/carcasa/](../tools/carcasa/).

**Cómo probarla**
1. Saca y vuelve a poner el fondo con la electrónica.
2. Pon el plato sobre la plataforma: queda centrado en el marco y la plataforma no roza el hueco.
3. Aprieta la tapa de la base junto a la torre: no se hunde.

**Terminada cuando** todas las piezas están pegadas y a escuadra, el comedero no cojea, el recipiente del dispensador apoya derecho en el estante y el fondo sale y entra sin desmontar nada más.

---

## Fase 3. Lector RFID

**Objetivo.** Reconocer la chapita del collar a la distancia real a la que cuelga cuando el gato come.

**Componentes**

| Componente | Cant. | USD |
| --- | --- | --- |
| RDM6300 + antena del kit | 1 | 3,00 |
| Chapita EM4100 de collar | 2 | 1,00 |
| Collar con cierre de seguridad | 1 | 5,00 |

**Montaje.** RDM6300 en +5V_RF; su TX a GPIO16 con el divisor 10k/20k. La antena va vertical por dentro del borde delantero del marco en U (fase 2), con un cable de antena de 15 cm como máximo.

**Firmware.** Lectura por UART2 a 9600, validación del checksum, lista de chapitas autorizadas guardada en memoria. Alta de chapita: mantener BTN_SET y acercar la chapita. LED verde y pitido corto si está autorizada, rojo si no.

**Cómo probarla**
1. En banco, con la antena suelta: anota la distancia máxima de lectura (debería estar entre 3 y 5 cm).
2. Con la antena en el marco y el plato de cerámica puesto, cuelga la chapita a la altura del cuello del gato con la cabeza en el plato.
3. Prueba con el gato: el collar puesto unos días antes para que se acostumbre, y luego 10 visitas.
4. Pasa la segunda chapita sin darla de alta: debe salir como no autorizada.

**Terminada cuando** la chapita se lee en al menos 9 de cada 10 visitas reales del gato, en menos de 2 s, y una chapita no dada de alta se rechaza siempre.

---

## Fase 4. Báscula

**Objetivo.** Saber cuánto pesa lo que hay en el plato, con la precisión que necesita el dispensado.

**Componentes**

| Componente | Cant. | USD |
| --- | --- | --- |
| Celda de carga 1 kg + HX711 | 1 | 3,00 |
| Tornillos M4 o M5 para la celda | 2 | 0,40 |
| Tornillos M3 + tuercas (lote) | — | 4,00 |

**Montaje.** HX711 a +3V3, DT a GPIO32, SCK a GPIO33. La celda atornillada en voladizo: un extremo a la base y el otro a la plataforma del plato. La celda va sobre el MDF del fondo de la base y la plataforma es un disco de cartón doble, los dos preparados en la fase 2: el cartón solo se dobla y falsea la lectura.

**Firmware.** Tara con BTN_SET, factor de calibración guardado en memoria, lectura filtrada (media de varias muestras).

**Cómo probarla**
1. Tara con el plato vacío.
2. Calibra con una masa conocida (por ejemplo, 100 ml de agua = 100 g).
3. Pon y quita varias masas y compara.
4. Comprueba que nada roza la plataforma salvo la celda: empuja el borde y mira que vuelva al mismo valor.

**Terminada cuando** la lectura queda dentro de ±2 g en todo el rango de 0 a 500 g, y no deriva más de 2 g en una hora con el plato quieto.

---

## Fase 5. Presencia, nivel de tolva y hora

**Objetivo.** Saber cuándo llega y se va el gato, cuánto pienso queda y qué hora es aunque se caiga el Wi-Fi.

**Componentes**

| Componente | Cant. | USD |
| --- | --- | --- |
| Sensor ToF VL53L0X | 2 | 6,00 |
| RTC DS3231 (opcional) | 1 | 2,00 |

**Montaje.** Bus I²C en GPIO21/22 con una sola pareja de pull-ups de 4,7k. XSHUT del sensor de presencia a GPIO18 y del de nivel a GPIO19. El sensor de presencia va en la cuña de la torre, mirando casi en horizontal por encima del plato; el de nivel, en la tapa del recipiente del dispensador, mirando al pienso.

**Firmware.** Reasignar el sensor de presencia a 0x30 al iniciar. El sensor de presencia despierta la lectura RFID de la fase 3. Nivel de tolva en porcentaje. Hora desde el DS3231.

**Cómo probarla**
1. Un escáner I²C debe ver 0x29, 0x30 y 0x68.
2. Acerca la mano o al gato: la consola debe marcar «llega» y, unos segundos después de retirarla, «se va».
3. Llena y vacía una caja a la altura de la tolva y mira el porcentaje.
4. Desconecta la alimentación unos minutos: la hora debe seguir bien al volver.

**Terminada cuando** la presencia del gato se detecta en cada visita sin falsas alarmas con el plato vacío durante una hora, y el lector RFID solo se activa con presencia.

---

## Fase 6. Dispensado

**Objetivo.** Servir una ración por gramos, cortando cuando la báscula llega a la cantidad programada.

**Componentes**

| Componente | Cant. | USD |
| --- | --- | --- |
| Motor NEMA 17, 1,5 A | 1 | 9,00 |
| Driver TMC2209 | 1 | 4,00 |
| Reed switch + imán | 1 | 0,80 |
| Epoxi de dos componentes (acople) | 1 | 2,00 |

**El dosificador.** En el diseño era un sinfín impreso. En el prototipo lo sustituye un dispensador de cereal de 2 L con rueda de paletas de goma (comprado en la fase 2): el NEMA 17 gira el eje de la rueda en lugar de la perilla, con un acople hecho con el cubo de la perilla pegado al eje del motor con epoxi (supone que el eje de la rueda encaja en cruz; si resulta redondo, un acople rígido de 5 mm, ~2 USD).

**Montaje.** TMC2209 en +12V con 100 µF pegado al driver; VIO a +3V3; STEP/DIR/EN a GPIO26/25/27 con pull-up en EN; MS1 = MS2 = GND. Ajusta VREF a ≈1,0 V antes de conectar el motor. El motor va en una placa de MDF colgada bajo el estante del dispensador, a la derecha de la rueda; el reed a GPIO39, frente al imán de la tapa de la torre.

**Firmware.** Girar la rueda en tandas cortas (fracciones de vuelta) hasta que la báscula alcanza los gramos pedidos. Si la báscula no sube tras unas vueltas, invertir el giro, reintentar y avisar con LED y pitido. BTN_FEED sirve una ración manual. Parar el motor mientras se lee la chapita.

**Cómo probarla**
1. Mide los gramos por vuelta con tu pienso (con la rueda de paletas son muchos más que con un sinfín).
2. Pide 10 raciones de 20 g y anota lo que marca la báscula.
3. Tapa la salida a propósito para provocar un atasco: debe detectarlo y avisar.
4. Lee la chapita con el motor girando y comprueba cuánto cae la distancia de lectura.
5. Quita la tapa de la torre: el reed debe detectarlo.

**Terminada cuando** las raciones quedan dentro de ±3 g de lo pedido en 9 de cada 10 intentos, el atasco se detecta siempre y el gato no se asusta con el ruido del motor.

---

## Fase 7. Wi-Fi, horario y registro

**Objetivo.** Unir todo en la máquina de estados del ciclo (sin la tapa) y poder verlo y configurarlo desde el móvil.

**Componentes.** Ninguno nuevo.

**Firmware**
- Máquina de estados de la [especificación](especificacion.md#ciclo-de-operación), con el paso de la tapa vacío por ahora.
- Hora por NTP, con el DS3231 de respaldo.
- Horario de raciones: horas y gramos.
- Registro de visitas: hora, chapita, gramos servidos y gramos comidos.
- Página web servida por el ESP32 (o un servicio externo) para ver el registro, cambiar el horario, dar de alta chapitas y ver el nivel de la tolva.
- Aviso de tolva baja y de atasco.

**Cómo probarla**
1. Deja el comedero funcionando 3 días con el gato.
2. Compara las raciones registradas con el horario.
3. Corta el Wi-Fi un rato: el horario debe seguir cumpliéndose con la hora del DS3231.
4. Corta la luz y vuelve a darla: debe arrancar solo y conservar el horario y las chapitas.

**Terminada cuando** durante 3 días seguidos sirve todas las raciones a su hora, el registro coincide con lo que pasó y sobrevive a un corte de luz y de Wi-Fi sin perder la configuración.

---

## Fase 8. Tapa del plato

**Objetivo.** Que el plato solo quede abierto para el gato autorizado: la tapa se retira al reconocerlo y cierra despacio cuando se va.

**Componentes**

| Componente | Cant. | USD |
| --- | --- | --- |
| Motor 28BYJ-48 5 V | 1 | 2,50 |
| Driver ULN2003 | 1 | 1,00 |
| Final de carrera KW12 con rodillo | 2 | 1,00 |
| Sustituto del piñón y la cremallera | 1 | por definir |

**La transmisión.** El piñón y la cremallera eran piezas impresas. Para el prototipo se puede imprimir solo esas dos piezas con el PETG ya comprado, o usar otra transmisión suave, como un hilo enrollado en un carrete sobre el eje del motor.

**Montaje.** ULN2003 en +5V con 470 µF cerca; IN1–IN4 a GPIO13/17/14/15. Finales de carrera a GPIO36 (cerrada) y GPIO5 (abierta), con 100 nF contra rebotes. Tapa corrediza de cartón rígido o plástico liviano sobre dos guías, que se retira hacia atrás, lejos del gato, y pasa 3–5 mm sobre el borde del plato.

**Firmware.** Abrir en 4–6 s al leer una chapita autorizada. Cerrar tras 5 s sin presencia, despacio. Si el sensor de presencia detecta al gato mientras cierra, volver a abrir. Apagar las bobinas al terminar cada movimiento. Parar el motor durante la lectura de la chapita.

**Cómo probarla**
1. Sin el gato: abre y cierra 50 veces seguidas y comprueba que siempre para en los dos finales de carrera.
2. Pon la mano en el camino mientras cierra: debe detectarla y volver a abrir, y si llega a tocarla debe empujar muy poco.
3. Acerca una chapita no autorizada: la tapa sigue cerrada y se registra el intento.
4. Prueba con el gato varios días, empezando con la tapa siempre abierta y luego activando el cierre.

**Terminada cuando** la tapa abre en cada visita del gato autorizado, nunca abre con otra chapita, siempre vuelve a abrir si detecta al gato al cerrar y el gato sigue usando el comedero con normalidad.
