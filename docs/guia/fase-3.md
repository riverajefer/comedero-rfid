# Fase 3. Lector RFID

[← Fase 2](fase-2.md) · [Índice](README.md) · [Fase 4 →](fase-4.md)

**Objetivo:** reconocer la chapita del collar a la distancia real a la que cuelga cuando el gato come, y rechazar cualquier otra.

**Tiempo estimado:** una tarde para el montaje, y unos días para que el gato se acostumbre al collar.

## 1. Compras

| Componente | Cant. | USD aprox. | Nota |
| --- | --- | --- | --- |
| RDM6300 125 kHz con su antena | 1 | 3,00 | Comprueba que diga 125 kHz y EM4100 |
| Chapita EM4100 de collar, Ø25–30 mm | 2 | 1,00 | Una de repuesto; sirve para probar el rechazo |
| Collar con cierre de seguridad (breakaway) | 1 | 5,00 | Se abre solo si el gato se engancha |

Las resistencias de 10k y 20k ya venían en el lote de la fase 1.

## 2. Pídele al gato que use el collar

Empieza ya, mientras montas: ponle el collar con la chapita unos días antes de probar. Si al principio lo rechaza, déjaselo ratos cortos y ve alargándolos.

## 3. Prueba en banco (antes de montar nada en cartón)

![Esquema del lector RFID](../planos/fase-3-rfid.svg)

*Esquema: [fase-3-rfid.svg](../planos/fase-3-rfid.svg). Todos los planos en [docs/planos](../planos/README.md).*

1. Suelda los pines al RDM6300 si vienen sueltos y conecta la antena a los pines ANT1/ANT2 (no tienen polaridad).
2. Pon el RDM6300 en la protoboard A, cerca de la tira +5V_RF y lejos del buck.

| Pin del RDM6300 | Va a |
| --- | --- |
| +5V | tira **+5V_RF** (no al riel +5V general) |
| GND | GND |
| TX | resistencia 10k → **GPIO16** |
| GPIO16 | resistencia 20k → GND |
| RX | sin conectar |
| ANT1, ANT2 | antena del kit, cable de 15 cm como máximo |

El divisor 10k/20k baja los 5 V del TX a 3,3 V, que es lo máximo que aguanta el ESP32.

> **Prueba mínima (opcional):** si quieres probar solo el lector, sin LEDs ni botones, carga antes **`env:prueba_rfid`** ([firmware/src/prueba_rfid/main.cpp](../../firmware/src/prueba_rfid/main.cpp)). Solo necesita el ESP32 por USB y el RDM6300 con el divisor; alimenta el lector con una fuente de 5 V aparte y une su GND con el del ESP32 (por el pin VIN del ESP32 pueden llegar solo unos 4 V, y con eso el lector no responde). Imprime cada chapita en hexadecimal y en decimal; `r` muestra los bytes crudos y `e` las estadísticas.

3. Carga el entorno **`env:fase3`** (código en [firmware/src/fase3/main.cpp](../../firmware/src/fase3/main.cpp)) y abre el monitor serie.
4. Acerca la chapita a la antena. Debe aparecer algo como:

```
[   12034 ms] 0F00A1B2C3  no autorizada
```

5. Dala de alta: **mantén pulsado SET** (los LED se ponen azules) y acércala. Suena un triple pitido y sale `ALTA: 0F00A1B2C3`. Suelta SET.
6. Acércala otra vez: ahora sale `AUTORIZADA`, LED verde y un pitido.
7. Mide la distancia máxima de lectura con una regla, acercando la chapita de frente desde lejos. Apúntala. Lo normal está entre 3 y 5 cm.
8. Pasa la segunda chapita sin darla de alta: debe salir `no autorizada` y LED rojo.

Comandos de consola: `l` lista las chapitas autorizadas, `b` las borra todas, `e` muestra estadísticas (lecturas, rechazos y tramas con error).

Si la distancia es menor de 2 cm, mira «Si algo falla» antes de seguir.

## 4. Antena en el marco

La base y el marco en U ya están armados desde la [fase 2](fase-2.md). Aquí solo se coloca la antena.

1. Pega la antena **vertical** por dentro del borde delantero (del lado del plato), centrada de lado a lado y con su centro a unos 25 mm sobre la base.
2. Nada metálico a menos de 5 cm de la antena: ni tornillos, ni grapas, ni papel de aluminio.
3. Pasa el cable de la antena por el agujero de Ø6 que dejaste en la base, justo detrás del borde delantero, hasta el RDM6300, que va en la protoboard dentro de la base. Si tienes que alargarlo, no superes 15 cm en total y trenza los dos hilos.

## 5. Prueba en el marco

1. Con el plato puesto, cuelga la chapita de un hilo a la altura a la que la lleva tu gato cuando come (mídelo con el collar puesto y la cabeza agachada; suelen ser 2–4 cm por delante del borde del plato).
2. Mueve la chapita de lado a lado y a distintas alturas: anota dónde deja de leer.
3. Ahora prueba con el gato: pon algo de comida en el plato y deja que coma 10 veces (puede ser a lo largo de un par de días). Con el monitor serie abierto, anota cuántas visitas leyeron la chapita y cuánto tardó desde que metió la cabeza.

## 6. Comprobaciones

- [ ] La chapita se lee a 3 cm o más de la antena en banco.
- [ ] En el marco, se lee en toda la zona donde cuelga el collar cuando el gato come.
- [ ] Con el gato, lee en al menos 9 de cada 10 visitas.
- [ ] La lectura llega en menos de 2 s desde que el gato mete la cabeza.
- [ ] La chapita no dada de alta sale siempre `no autorizada`.
- [ ] Tras desenchufar y volver a enchufar, la chapita sigue autorizada (comando `l`).

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| No sale nada en la consola | TX no llega a GPIO16, divisor mal puesto, o el lector sin tensión en +5V_RF |
| Sale `tramas con error` alto en `e` | Ruido: comprueba que el RDM6300 va a +5V_RF y no a +5V, y que GND es común |
| Lee a menos de 2 cm | Metal cerca de la antena, cable de antena largo, o alimentación con rizado. Prueba a alimentarlo un momento con un cargador USB de 5 V aparte: si mejora, el problema es el buck |
| Lee en banco pero no en el marco | La antena queda tapada por el plato o inclinada: debe estar vertical y la chapita pasar de frente |
| Lee bien la chapita en la mano pero no en el gato | La chapita cuelga de lado o detrás del cuello: prueba con otra anilla o un collar más ajustado |
