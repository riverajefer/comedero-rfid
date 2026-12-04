# Conexiones

## Rieles de alimentación

| Riel | Origen | Alimenta |
| --- | --- | --- |
| +12V | Jack J1 → PTC 2 A (F1) → Schottky 1N5822 (D1) → 470 µF/25 V (C1) | TMC2209 (VM), entrada del buck |
| +5V | Buck 12→5 V, ≥3 A | ESP32 (VIN), ULN2003 + 28BYJ-48, WS2812B, 74AHCT125, zumbador |
| +5V_RF | +5V → bobina 10 µH → 220 µF + 100 nF a GND | Solo el RDM6300 |
| +3V3 | Regulador del ESP32 | HX711, VL53L0X ×2, DS3231, VIO del TMC2209, pull-ups |

GND en estrella desde C1. 100 nF junto a cada módulo.

## Por módulo

**RDM6300**
- VCC → +5V_RF, GND → GND
- TX → 10k → RF_RX (GPIO16); RF_RX → 20k → GND
- ANT1/ANT2 → bobina del kit en el borde delantero, cable de 15 cm como máximo

**TMC2209 (standalone)**
- VM → +12V con 100 µF/25 V pegado al driver; VIO → +3V3
- STEP/DIR/EN → GPIO26/25/27; EN con pull-up 10k a 3V3
- MS1 = MS2 = GND (1/8 de paso); VREF ≈ 1,0 V
- A1/A2/B1/B2 → bobinas A y B del NEMA 17

**ULN2003 + 28BYJ-48**
- IN1–IN4 → GPIO13/17/14/15; +5V con 470 µF cerca de la placa

**HX711**
- VCC → +3V3; DT → GPIO32; SCK → GPIO33
- E+ rojo, E− negro, A− blanco, A+ verde (colores típicos de la celda)

**Bus I²C**
- SDA/SCL → GPIO21/22, una sola pareja de pull-ups de 4,7k a +3V3
- VL53L0X #1 (presencia): XSHUT → GPIO18; se reasigna a 0x30 al iniciar
- VL53L0X #2 (nivel de tolva): XSHUT → GPIO19; queda en 0x29
- DS3231 (opcional): 0x68

**Entradas e interfaz**
- BTN_FEED, BTN_SET, LID_REED, LID_OPEN, LID_CLOSED: 10k a +3V3, contacto a GND, 100 nF contra rebotes en los finales de carrera
- BUZ → 1k → base del 2N2222; zumbador de 5 V en el colector
- LED_DIN → 74AHCT125 (a 5 V) → 330 Ω → WS2812B ×3
