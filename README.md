# Comedero RFID para gato

Comedero automático con ESP32 que solo abre el plato cuando reconoce la chapita RFID del collar del gato autorizado. Dispensa por gramos (con un sinfín en el diseño final; con un dispensador de cereal de rueda de paletas en el prototipo de cartón) y registra cuánto come con una báscula bajo el plato.

**Estado:** diseño v1. Nada se ha construido ni probado todavía. Las medidas son de diseño y el firmware aún no existe.

## Cómo funciona

1. Un sensor ToF en la torre detecta que el gato se acerca.
2. El lector RDM6300 (125 kHz) lee la chapita EM4100 del collar desde el borde delantero del marco.
3. Si la chapita está autorizada, una tapa corrediza se retira hacia atrás, lejos del gato.
4. Si toca ración, el dosificador dispensa hasta que la báscula marca los gramos programados.
5. La báscula registra cuánto come.
6. Cuando el gato se va, la tapa cierra despacio. Si encuentra algo en su camino, retrocede.

## Especificaciones principales

| | |
| --- | --- |
| Medidas | 240 × 310 × 408 mm |
| Tolva | 2 L |
| Alimentación | 12 V / 3 A |
| Controlador | ESP32-DevKitC V4 (WROOM-32E) |
| Lector | RDM6300, 125 kHz, chapita EM4100 de collar |
| Dosificador | Sinfín Ø34 mm, NEMA 17 + TMC2209 |
| Tapa | Corrediza, 28BYJ-48 + ULN2003, piñón y cremallera |
| Báscula | Celda de 1 kg + HX711 |
| Sensores | 2 × VL53L0X (presencia y nivel de tolva) |
| Material | PETG (unos 650 g) y TPU 95A |
| Costo aproximado | ~121 USD en componentes (ver [BOM](docs/hardware/bom.csv)) |

## Estructura del repositorio

```
docs/
  especificacion.md        Decisiones de diseño, montaje, calibración y riesgos
  fases.md                 Plan del prototipo por fases, con compras y pruebas
  guia/                    Guía de montaje paso a paso de cada fase
  planos/                  Esquemas eléctricos en SVG (general y por fase)
  carcasa/                 Despiece de la carcasa de cartón (SVG) y vista 3D
  hardware/
    bom.csv                Lista de materiales con precio aproximado
    pines.md               Mapa de pines del ESP32
    conexiones.md          Rieles de alimentación y conexiones por módulo
  mecanica/
    piezas.md              Piezas impresas y mecanismo de la tapa
  visuales/
    visor-3d.html          Modelo 3D despiezable, planos, esquemático y pines
    animacion.html         Animación 3D de una visita
    despiece-tapa.html     Despiece y cortes del mecanismo de la tapa
cad/                       Modelos paramétricos (pendiente)
firmware/                  Firmware del ESP32: un entorno PlatformIO por fase
tools/planos/              Generador de los esquemas SVG
tools/carcasa/             Modelo de la carcasa de cartón y generador del despiece y la vista 3D
```

Los archivos de `docs/visuales/` y `docs/carcasa/visor-3d.html` se abren directamente en el navegador (necesitan internet para cargar three.js).

## Próximos pasos

El prototipo (carcasa de cartón paja, electrónica en protoboard) se monta en 8 fases: alimentación, carcasa de cartón, lector, báscula, sensores, dispensado, Wi-Fi y, al final, la tapa del plato. Ver [docs/fases.md](docs/fases.md) y la [guía paso a paso](docs/guia/README.md).

## Seguridad

- El collar debe tener cierre de seguridad (breakaway).
- La tapa solo cierra tras 5 s sin presencia y con muy poca fuerza (menos de 2 N, estimado).
- El PETG no es de grado alimentario certificado. Para la tolva conviene un recipiente comercial para alimentos con el embudo impreso debajo.
