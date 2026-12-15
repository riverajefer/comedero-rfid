// Mapa de pines del ESP32-DevKitC V4. Coincide con docs/hardware/pines.md.
#pragma once

// Lector RFID RDM6300 (UART2, solo recepción)
constexpr int PIN_RF_RX = 16;

// Sinfín: TMC2209 en modo standalone
constexpr int PIN_STEP = 26;
constexpr int PIN_DIR  = 25;
constexpr int PIN_EN   = 27;   // activo en BAJO

// Tapa: ULN2003 + 28BYJ-48
constexpr int PIN_LID_IN1 = 13;
constexpr int PIN_LID_IN2 = 17;
constexpr int PIN_LID_IN3 = 14;
constexpr int PIN_LID_IN4 = 15;

// Báscula HX711
constexpr int PIN_HX_DT  = 32;
constexpr int PIN_HX_SCK = 33;

// Bus I2C: 2 x VL53L0X + reloj DS1307 (o DS3231)
constexpr int PIN_SDA    = 21;
constexpr int PIN_SCL    = 22;
constexpr int PIN_XSHUT1 = 18;  // VL53L0X de presencia (torre)
constexpr int PIN_XSHUT2 = 19;  // VL53L0X de nivel (tolva)

// Interfaz
constexpr int PIN_LED_DIN  = 23;  // WS2812B x3 vía 74AHCT125
constexpr int PIN_BUZ      = 4;   // zumbador vía 2N2222
constexpr int PIN_BTN_FEED = 34;  // botón de ración manual (pull-up externo)
constexpr int PIN_BTN_SET  = 35;  // botón de tara / alta de chapita (pull-up externo)

// Entradas de contacto (todas con pull-up de 10k a 3V3: en BAJO = contacto cerrado)
constexpr int PIN_HOPPER_REED = 39;  // reed de la tapa de la tolva
constexpr int PIN_LID_CLOSED  = 36;  // final de carrera: tapa cerrada
constexpr int PIN_LID_OPEN    = 5;   // final de carrera: tapa abierta

constexpr int NUM_LEDS = 3;
