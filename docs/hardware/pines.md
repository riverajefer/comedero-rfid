# Mapa de pines del ESP32-DevKitC V4

| GPIO | Red | Conecta a | Nota |
| --- | --- | --- | --- |
| 16 | RF_RX | RDM6300 TX | UART2 9600 8N1; divisor 10k/20k (el TX es de 5 V) |
| 26 | STEP | TMC2209 STEP | |
| 25 | DIR | TMC2209 DIR | |
| 27 | EN | TMC2209 EN | Activo en bajo; pull-up 10k para que el motor quede libre al arrancar |
| 13 | LID_IN1 | ULN2003 IN1 | Bobinas del 28BYJ-48; apagarlas al terminar cada movimiento |
| 17 | LID_IN2 | ULN2003 IN2 | Libre porque no hace falta TX al lector |
| 14 | LID_IN3 | ULN2003 IN3 | Saca PWM al arrancar: el motor puede vibrar un instante |
| 15 | LID_IN4 | ULN2003 IN4 | Pin de arranque; en bajo solo silencia el log de arranque |
| 32 | HX_DT | HX711 DOUT | |
| 33 | HX_SCK | HX711 PD_SCK | |
| 21 | SDA | VL53L0X ×2, DS3231 | Pull-up 4,7k a 3V3 |
| 22 | SCL | VL53L0X ×2, DS3231 | Pull-up 4,7k a 3V3 |
| 18 | XSHUT1 | VL53L0X de presencia (torre) | Para reasignar la dirección I²C al iniciar |
| 19 | XSHUT2 | VL53L0X de nivel (tolva) | |
| 23 | LED_DIN | WS2812B ×3 | Vía 74AHCT125 a 5 V + 330 Ω |
| 4 | BUZ | Zumbador vía 2N2222 | Base con 1k |
| 34 | BTN_FEED | Botón de ración manual | Solo entrada: pull-up 10k externo |
| 35 | BTN_SET | Botón de tara / alta de chapita | Solo entrada: pull-up 10k externo |
| 39 | LID_REED | Reed de la tapa de la tolva | Solo entrada: pull-up 10k externo |
| 36 | LID_CLOSED | Final de carrera tapa cerrada | Solo entrada: pull-up 10k externo |
| 5 | LID_OPEN | Final de carrera tapa abierta | Pull-up 10k; queda en alto al arrancar, como pide el pin |

Quedan libres GPIO2 y GPIO12. Ambos son pines de arranque: úsalos solo como salidas.
