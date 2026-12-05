# Fase 6. Wi-Fi, horario y registro

[← Fase 5](fase-5.md) · [Índice](README.md) · [Fase 7 →](fase-7.md)

**Objetivo:** unir todo en el ciclo completo del comedero (todavía sin tapa) y poder verlo y configurarlo desde el móvil.

**Tiempo estimado:** una tarde para ponerlo en marcha y 3 días de prueba con el gato.

## 1. Compras

Ninguna. Esta fase es solo firmware.

## 2. Qué hace el firmware completo

El código está en [firmware/src/comedero/](../../firmware/src/comedero/). Es el mismo para las fases 6 y 7; en la fase 6 se compila sin la tapa.

**El ciclo de una visita**

1. **Reposo.** El sensor de presencia vigila el plato. El lector RFID se ignora.
2. **Lectura.** Llega el gato: se escucha el lector mientras siga delante.
   - Chapita no autorizada: se registra el intento y se sigue escuchando.
   - Se va sin que se lea nada: se registra «visita sin lectura».
3. **Chapita autorizada:** pitido corto. Si hay gramos pendientes del horario, se dispensan.
4. **Comiendo.** Se guarda el peso del plato. Si aparece otra chapita, se registra.
5. **Se va el gato** (5 s sin presencia): se calcula cuánto comió (peso al empezar menos peso al terminar) y se registra la visita.

**El horario**

- Hasta 6 raciones al día, cada una con hora, gramos y si está activa. Al principio vienen 7:00 y 18:00 con 25 g.
- Cuando llega la hora de una ración, sus gramos quedan **pendientes**. Se sirven en la siguiente visita del gato autorizado. Si se acumulan varias, el tope es 100 g.
- Lo pendiente se guarda en memoria: no se pierde con un corte de luz.

**La hora**

- Se sincroniza por internet (NTP) en cuanto hay Wi-Fi, y entonces se copia al DS3231.
- Al arrancar sin Wi-Fi se toma del DS3231. Sin Wi-Fi ni DS3231 no hay hora y el horario no se cumple (la página lo avisa).
- La zona horaria es Colombia (UTC−5). Si cambia, edita `ZONA_HORARIA` en `src/comedero/comedero.h`.

**El registro**

Cada evento se guarda en la memoria del ESP32 en un archivo CSV: fecha, evento, chapita, gramos servidos, gramos comidos y detalle. A los 100 KB se archiva el anterior y se empieza uno nuevo. Eventos posibles: `arranque`, `racion_programada`, `dispensado`, `fallo_dispensado`, `visita`, `visita_sin_lectura`, `chapita_rechazada`, `otra_chapita_comiendo`, `alta_chapita`, `baja_chapita`, `tara`, `horario_cambiado`, `tolva_baja` (y en la fase 7 `fallo_tapa` y `tapa_reabre`).

**Los LED**

| LED | Significado |
| --- | --- |
| 1 | Verde: Wi-Fi conectado. Rojo: sin Wi-Fi |
| 2 | Azul: hay una visita en curso |
| 3 | Amarillo: tolva por debajo del 15 %. Rojo: el último dispensado falló (atasco o tolva vacía) |
| Los tres azules | Modo alta de chapita activo |

**Los botones**

- RACIÓN: sirve 20 g en el momento (solo si no hay una visita en curso).
- SET (corto): tara.
- SET mantenido mientras se acerca una chapita: la da de alta.

## 3. Configurar el Wi-Fi

1. En `firmware/include/`, copia `secrets.example.h` como `secrets.h`.
2. Escribe el nombre y la clave de tu red de 2,4 GHz (el ESP32 no usa redes de 5 GHz):

```cpp
#define WIFI_SSID "MiCasa"
#define WIFI_PASS "mi-clave"
```

`secrets.h` está en `.gitignore`: no se sube al repositorio.

## 4. Cargar y abrir la página

1. Carga **`env:fase6`** y abre el monitor serie. Debe salir:

```
== Comedero RFID (sin tapa) ==
DS3231: sí. Hora: 2026-12-05 18:30:12
Conectando a MiCasa.....
Wi-Fi OK. Abre http://192.168.1.57 o http://comedero.local
Referencia de presencia: 400 mm
[registro] 2026-12-05 18:30:15,arranque,,,,sin tapa
```

2. Desde el móvil, conectado a la misma red, abre **http://comedero.local**. En Android, si no funciona, usa la IP que sale en la consola.
3. La página muestra la hora, el estado, el peso del plato, el nivel de la tolva y lo pendiente; y deja servir una ración, hacer la tara, editar el horario, dar de alta o quitar chapitas y ver los últimos 40 eventos. Se recarga sola cada 30 s.

Las chapitas, la calibración de la báscula, los niveles de la tolva y el sentido del sinfín se conservan de las fases anteriores.

## 5. Ponerlo en marcha

1. Haz la tara con el plato vacío (botón «Tara» de la página).
2. Revisa en «Chapitas autorizadas» que esté la del gato.
3. Ajusta el horario a lo que come tu gato. Para probar rápido, programa una ración para dentro de 2 minutos, espera a que salga `racion_programada` en el registro y deja que el gato venga.
4. Llena la tolva.

## 6. Prueba de 3 días

Déjalo funcionando 3 días con el gato y, cada día, descarga el registro completo (enlace «Descargar registro completo») y revisa:

- Que cada hora del horario tenga su `racion_programada`.
- Que después venga un `dispensado` con los gramos correctos en la primera visita del gato.
- Que las `visita` tengan gramos comidos razonables.
- Que no haya `fallo_dispensado` ni `visita_sin_lectura` frecuentes.

Durante esos días, provoca a propósito:

1. **Corte de Wi-Fi:** apaga el router una hora que incluya una ración. La ración debe programarse igual (con la hora del DS3231) y el LED 1 pasar a rojo y volver a verde.
2. **Corte de luz:** desenchufa el comedero 5 minutos. Al volver, debe arrancar solo, con el mismo horario, las mismas chapitas y lo pendiente.
3. **Tolva baja:** deja que baje del 15 %: LED 3 en amarillo y aviso en la página.

## 7. Comprobaciones

- [ ] La página abre desde el móvil.
- [ ] Durante 3 días seguidos, todas las raciones se programaron a su hora y se sirvieron en la siguiente visita.
- [ ] El registro coincide con lo que viste pasar.
- [ ] Un corte de Wi-Fi no impide las raciones.
- [ ] Tras un corte de luz conserva horario, chapitas y pendiente.
- [ ] El aviso de tolva baja aparece en el LED y en la página.

**La fase está terminada** cuando todas las casillas están marcadas.

## Si algo falla

| Síntoma | Causa probable |
| --- | --- |
| `Sin Wi-Fi configurado` | Falta `include/secrets.h` |
| No conecta | Red de 5 GHz, clave mal escrita, o el router demasiado lejos |
| `comedero.local` no abre | Algunos Android no resuelven `.local`: usa la IP |
| La página tarda o no responde a veces | Mientras dispensa o mueve la tapa, el ESP32 no atiende la página: espera unos segundos |
| `sin hora` en la página | Ni NTP ni DS3231: revisa el Wi-Fi y la pila del DS3231 |
| Los gramos comidos salen negativos o raros | El gato apoya la pata en el plato: es normal alguna lectura rara; el firmware nunca registra menos de 0 |
| Muchas `visita_sin_lectura` | El gato come de lado: ajusta el marco en U para que tenga que entrar de frente |
