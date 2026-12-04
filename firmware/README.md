# Firmware

Pendiente. El plan es un proyecto PlatformIO para el ESP32-DevKitC con:

- Máquina de estados del ciclo (ver [especificación](../docs/especificacion.md#ciclo-de-operación))
- Lectura del RDM6300 por UART2 y lista de chapitas autorizadas
- Control del sinfín (TMC2209) y de la tapa (28BYJ-48) con finales de carrera
- Báscula HX711 con tara y calibración
- Horario de raciones (NTP, con respaldo en el DS3231)
- Registro de visitas y consumo por Wi-Fi
