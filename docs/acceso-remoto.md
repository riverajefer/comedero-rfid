# Usar el comedero desde fuera de casa

La placa se conecta hacia afuera a un servidor de mensajes (MQTT) y la página del celular se conecta al mismo servidor. No se abre ningún puerto del router ni hace falta un computador encendido en casa.

```
ESP32 (casa) ──TLS──> EMQX Serverless <──TLS── página remota (celular)
```

- Código de la placa: [`firmware/arduino/dispensador_web/dispensador_web.ino`](../firmware/arduino/dispensador_web/dispensador_web.ino)
- Página remota: [`docs/remoto/`](remoto/), publicada con GitHub Pages en `https://riverajefer.github.io/comedero-rfid/remoto/`

La página de casa (`http://comedero.local`) sigue igual, y el horario se cumple aunque no haya internet.

## 1. Crear el servidor (gratis)

1. Crea una cuenta en [EMQX Cloud](https://www.emqx.com/en/cloud/serverless-mqtt) y pulsa **New Deployment**.
2. Elige **Serverless** y deja **Spend Limit** en `0`: así nunca cobra. Si se acabara la cuota gratis del mes, se detiene. Pulsa **Deploy**.
3. En la vista general del despliegue copia la dirección, que termina en `.emqxsl.com`.
4. En **Access Control > Authentication** crea dos usuarios, cada uno con una clave larga y distinta:
   - `placa`, para el ESP32.
   - `celular`, para la página. Si pierdes el celular, borras solo este.

La cuota gratis es de 1 millón de minutos de conexión y 1 GB al mes. Una placa conectada todo el mes usa unos 45.000 minutos.

## 2. Cargar la placa

1. En `dispensador_web.ino` llena `WIFI_NOMBRE`, `WIFI_CLAVE`, `NUBE_SERVIDOR` (solo la dirección, sin `https://` ni puerto), `NUBE_USUARIO` y `NUBE_CLAVE`.
2. En el IDE de Arduino elige **Herramientas > Partition Scheme > Huge APP (3MB No OTA/1MB SPIFFS)**. Con la partición normal cabe muy justo (98 % en la versión 4.0.0 de la placa). La ración y las horas guardadas no se pierden.
3. Carga y abre el monitor serie. Debe decir `Nube conectada: ya se puede usar la página remota.`

No subas al repositorio el archivo con tus claves: es público.

## 3. Publicar la página

En GitHub, **Settings > Pages**: *Deploy from a branch*, rama `main`, carpeta `/docs`. En un par de minutos queda en la dirección de arriba. La página es pública, pero no lleva ninguna clave: sin usuario y clave no muestra ni hace nada.

Ábrela en el celular con los datos móviles, escribe la clave del usuario `celular`. Se recuerda en ese navegador hasta pulsar **Salir**. El servidor y el usuario están fijos al comienzo de `docs/remoto/app.js`; la clave nunca va ahí, porque el archivo es público.

## Si algo falla

| Qué pasa | Qué revisar |
| --- | --- |
| Monitor: «La nube rechazó la conexión» | Usuario o clave de la placa, o servidor mal copiado |
| Monitor: «No se pudo hablar con la nube» | `NUBE_SERVIDOR` y que haya internet |
| La página dice «sin conexión» | La placa no tiene corriente o Wi-Fi. Puede tardar hasta un minuto y medio en notarse |
| La página no confirmó una ración | Mira «Última ración» antes de repetir |
| Dejó de funcionar tras un mes apagado | EMQX detiene el servidor a los 30 días sin conexiones: actívalo de nuevo en su consola |

## Cómo se hablan

| Tema | Sentido | Contenido |
| --- | --- | --- |
| `comedero/estado` | placa → página, retenido | Lo mismo que `/estado`: hora, próxima y última ración, configuración |
| `comedero/conexion` | placa → página, retenido | `1` conectada, `0` caída (lo pone el servidor) |
| `comedero/orden` | página → placa | `id=…&accion=dispensar` o `id=…&accion=guardar&adelante=…&atras=…&rpm=…&horas=06:00,11:00` |
| `comedero/respuesta` | placa → página | `{"id","fase","texto"}`, con fase `recibida`, `lista` o `error` |

Las órdenes van con QoS 0 y sin retener. Si la placa está apagada, la orden se pierde: nunca sirve una ración horas después. También descarta las que esperaron más de 20 s.
