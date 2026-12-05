# Firmware

Proyecto PlatformIO para el ESP32-DevKitC V4. Hay un entorno por fase del [plan](../docs/fases.md); la [guía de montaje](../docs/guia/README.md) explica cuándo cargar cada uno y qué comprobar.

| Entorno | Código | Qué hace |
| --- | --- | --- |
| `fase1` | `src/fase1/` | Prueba LEDs, zumbador y botones |
| `fase2` | `src/fase2/` | Lector RFID y alta de chapitas |
| `fase3` | `src/fase3/` | Báscula: tara, calibración y deriva |
| `fase4` | `src/fase4/` | Presencia, nivel de tolva y hora (DS3231) |
| `fase5` | `src/fase5/` | Sinfín: gramos por vuelta, dispensado por peso, atascos |
| `fase6` | `src/comedero/` | Firmware completo sin tapa: ciclo, Wi-Fi, horario, registro y página web |
| `fase7_tapa` | `src/fase7_tapa/` | Prueba de la tapa sola |
| `fase7` | `src/comedero/` | Firmware completo con tapa |

```
pio run -e fase1 -t upload    # compilar y cargar
pio device monitor            # consola serie a 115200
```

## Estructura

- `include/pines.h`: mapa de pines (el mismo de `docs/hardware/pines.md`).
- `include/*.h`: módulos que comparten las fases (botones, LEDs, lector, chapitas, báscula, sensores, sinfín, dispensador, tapa).
- `include/secrets.example.h`: cópialo como `secrets.h` con tu Wi-Fi (fases 6 y 7). `secrets.h` no se sube al repositorio.

La calibración de la báscula, las chapitas, los niveles de la tolva y los sentidos de los motores se guardan en la memoria del ESP32 (Preferences) y pasan de una fase a la siguiente.

## Estado

Escrito pero aún no probado en el hardware real: la primera compilación y las primeras pruebas se hacen al montar cada fase.
