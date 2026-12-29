# Firmware

Proyecto PlatformIO para el ESP32-DevKitC V4. Hay un entorno por fase del [plan](../docs/fases.md); la [guía de montaje](../docs/guia/README.md) explica cuándo cargar cada uno y qué comprobar.

| Entorno | Código | Qué hace |
| --- | --- | --- |
| `fase1` | `src/fase1/` | Prueba LEDs, zumbador y botones |
| — | — | La fase 2 es la carcasa de cartón: no lleva firmware |
| `fase3` | `src/fase3/` | Lector RFID y alta de chapitas |
| `fase4` | `src/fase4/` | Báscula: tara, calibración y deriva |
| `fase5` | `src/fase5/` | Presencia, nivel de tolva y hora (DS3231) |
| `fase6` | `src/fase6/` | Sinfín: gramos por vuelta, dispensado por peso, atascos |
| `fase7` | `src/comedero/` | Firmware completo sin tapa: ciclo, Wi-Fi, horario, registro y página web |
| `fase8_tapa` | `src/fase8_tapa/` | Prueba de la tapa sola |
| `fase8` | `src/comedero/` | Firmware completo con tapa |

```
pio run -e fase1 -t upload    # compilar y cargar
pio device monitor            # consola serie a 115200
```

## Sketch del prototipo (IDE de Arduino)

`arduino/dispensador_web/dispensador_web.ino` es el dispensador con horario y página web, en un solo archivo. Se maneja en casa y también [desde fuera](../docs/acceso-remoto.md).

## Estructura

- `include/pines.h`: mapa de pines (el mismo de `docs/hardware/pines.md`).
- `include/*.h`: módulos que comparten las fases (botones, LEDs, lector, chapitas, báscula, sensores, sinfín, dispensador, tapa).
- `include/secrets.example.h`: cópialo como `secrets.h` con tu Wi-Fi (fases 7 y 8). `secrets.h` no se sube al repositorio.

La calibración de la báscula, las chapitas, los niveles de la tolva y los sentidos de los motores se guardan en la memoria del ESP32 (Preferences) y pasan de una fase a la siguiente.

## Estado

Escrito pero aún no probado en el hardware real: la primera compilación y las primeras pruebas se hacen al montar cada fase.
