# Especificación v1

## Decisiones de diseño

| Decisión | Elección | Por qué |
| --- | --- | --- |
| Lector RFID | RDM6300, 125 kHz EM4100, UART 9600 | Cuesta unos 3 USD. Lee solo a 3–5 cm y no lee microchips implantados |
| Antena | Bobina del kit (~45 × 30 mm), vertical en el borde delantero del marco | Con la cabeza en el plato, la chapita cuelga a 2–4 cm de ese borde |
| Alimentación del lector | +5 V del buck con filtro LC (10 µH + 220 µF), riel aparte | El rizado del buck acorta el alcance |
| Dosificador | Sinfín horizontal Ø34 mm, paso 25, NEMA 17 + TMC2209 | Dosis repetible; stealthChop lo hace casi silencioso |
| Cierre | Tapa corrediza hacia atrás, 28BYJ-48 + cremallera | Al abrir se aleja del gato; al cerrar empuja con menos de 2 N |
| Báscula | Barra de 1 kg + HX711 bajo el plato | Dosifica por peso real y detecta atascos |
| Presencia y nivel | 2 × VL53L0X (torre, mirando al plato, y tolva) | Despierta la lectura RFID y avisa de tolva vacía |
| Plato | Cerámica Ø144 mm | Higiénico y no metálico: el metal cerca de la bobina la desintoniza |
| Contorno del plato | Marco en U abierto por arriba | Obliga a comer de frente, con el collar sobre la antena |

## Ciclo de operación

1. **Reposo.** Tapa cerrada; el ToF de la torre vigila el plato.
2. **Presencia.** El ToF detecta al gato y despierta el lector.
3. **Lectura.** El RDM6300 lee la chapita durante unos 2 s, con los dos motores quietos para no meter ruido en la antena.
4. **Decisión.** Si la chapita no está autorizada, la tapa sigue cerrada y se registra el intento.
5. **Apertura.** La tapa se retira hacia atrás en 4–6 s.
6. **Dispensado.** Si toca ración, el sinfín gira hasta que la báscula marca los gramos programados.
7. **Comida.** La báscula registra cuánto come. El firmware relee la chapita cada 2 s.
8. **Cierre.** Tras 5 s sin presencia, la tapa avanza despacio. Si el ToF detecta al gato o el motor se frena, vuelve a abrir.

## Montaje y calibración

Monta y prueba por subsistemas, de la alimentación hacia fuera.

1. **Alimentación.** Monta J1, F1, D1 y C1. Ajusta el buck a 5,05 V sin carga y comprueba +5V_RF después del filtro LC; su rizado debe quedar bajo 20 mV pico a pico.
2. **ESP32 y bus I²C.** Conecta los dos VL53L0X y el DS3231. Tras reasignar con XSHUT deben verse 0x29, 0x30 y 0x68.
3. **Lector en banco.** Alimenta el RDM6300 desde +5V_RF y lee su TX con un adaptador USB-TTL a 9600 baudios. Mide la distancia de lectura de la chapita.
4. **Antena en el marco.** Prueba con la chapita colgando a la altura del cuello del gato con la cabeza en el plato.
5. **Motor y sinfín.** Ajusta VREF del TMC2209 a ≈1,0 V. Mide los gramos por vuelta con tu pienso (suele estar entre 4 y 8 g).
6. **Báscula.** Calibra con una masa conocida y comprueba que nada toca la plataforma salvo la celda.
7. **Tapa.** Ajusta los finales de carrera; la tapa debe pasar 3–5 mm sobre el borde del plato. Con la mano en su camino, el motor debe patinar en vez de empujar fuerte.
8. **Ruido.** Lee la chapita con el motor girando. Si la distancia cae mucho, el firmware debe parar el motor durante la lectura.

## Riesgos

| Riesgo | Consecuencia | Mitigación |
| --- | --- | --- |
| La chapita no se lee o se pierde | El gato no logra abrir la tapa | Probar en banco; chapita de repuesto; plan B: WL-134 (134,2 kHz) con antena de 97 × 97 mm |
| La tapa empuja al gato al cerrar | Lesión o miedo al comedero | Abre alejándose del gato; cierra solo tras 5 s sin presencia, despacio y con poca fuerza; borde de TPU |
| Atasco del sinfín | No dispensa | La báscula no sube → invertir giro y avisar |
| Ruido del motor | El gato evita el comedero | stealthChop, aislar el motor con goma, dispensar en tandas cortas |
| Corte de luz | Sin comida | El DS3231 conserva la hora; UPS 18650 como mejora opcional |
| El otro gato come con la tapa abierta | Come la ración | Marco que solo deja comer de frente y relectura cada 2 s. El prototipo es para un gato |
