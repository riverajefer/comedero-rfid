// Dispensador con horario configurable desde una página web (ESP32 + DS1307 + NEMA 17 con TMC2209).
// La ración (vueltas adelante, vueltas atrás, rpm) y las horas se cambian desde el celular o el
// computador, en la misma red Wi-Fi, y quedan guardadas aunque se corte la luz.
// La hora de Colombia se toma de internet cada vez que se conecta al Wi-Fi, y con ella se corrige
// el reloj DS1307. Si la placa arranca sin internet, usa la hora del DS1307.
// Si el Wi-Fi se cae, el comedero sigue dispensando.
// Desde fuera de casa se maneja con la página remota, a través de un servicio en la nube (MQTT):
// la placa se conecta hacia afuera, así que no hay que abrir nada en el router.
//
// ANTES DE CARGAR: escribe abajo tu Wi-Fi y los tres datos de la nube. Los pasos para sacarlos están
// en docs/acceso-remoto.md del repositorio. Si dejas la nube sin llenar, todo funciona solo en casa.
// No subas a internet este archivo con tus claves puestas.
//
// Librería: RTClib (Adafruit). Lo del Wi-Fi ya viene con la placa ESP32.
// Placa: "ESP32 Dev Module". Monitor serie a 115200, con "Nueva línea".
// Conexiones: reloj SDA 21, SCL 22, VCC 5 V | driver STEP 26, DIR 25, EN 27.
//
// Comandos (escribe y pulsa Enter):
//   h 2026-12-21 14:36:00   poner el reloj en hora a mano (solo hace falta sin internet)
//   d                       dispensar una ración ahora (para probar)
//   i                       ver la hora, la próxima ración, la dirección de la página y la nube
#include <Wire.h>
#include <RTClib.h>
#include <WiFi.h>
#include <ESPmDNS.h>
#include <WebServer.h>
#include <Preferences.h>
#include <esp_sntp.h>
#include <mqtt_client.h>       // ya vienen con la placa ESP32
#include <esp_crt_bundle.h>
#include <time.h>

const char* WIFI_NOMBRE = "TU_WIFI";      // red de 2,4 GHz (el ESP32 no ve las de 5 GHz)
const char* WIFI_CLAVE  = "TU_CLAVE";
const char* NOMBRE_WEB  = "comedero";     // la página queda en http://comedero.local

const char* NUBE_SERVIDOR = "TU_SERVIDOR";   // por ejemplo x1234567.ala.us-east-1.emqxsl.com
const char* NUBE_USUARIO  = "placa";
const char* NUBE_CLAVE    = "TU_CLAVE_NUBE";

constexpr int PIN_SDA = 21, PIN_SCL = 22;
constexpr int PIN_STEP = 26, PIN_DIR = 25, PIN_EN = 27;   // EN activo en bajo
constexpr long PASOS_VUELTA = 1600;                       // 1/8 de paso
constexpr long UTC_COLOMBIA = -5 * 3600L;                 // Colombia no cambia de hora en el año
constexpr int MAX_HORAS = 12;
constexpr float MAX_VUELTAS = 3, MIN_RPM = 5, MAX_RPM = 30;

struct Config {
  float adelante, atras, rpm;
  int n;                          // cuántas horas hay
  int horas[MAX_HORAS];           // minutos desde medianoche, de menor a mayor
};
// Una orden que llegó de la página remota y espera su turno en loop().
struct Orden {
  uint32_t llegada;               // millis() al recibirla
  char texto[256];
};
// Valores de la primera vez; después manda lo que se guarde desde la página.
Config cfg = { 0.7, 0.7, 10, 4, { 6 * 60, 11 * 60, 17 * 60, 23 * 60 } };

RTC_DS1307 rtc;
WebServer web(80);
Preferences memoria;
bool hayRtc = false;
bool relojPerdioHora = false;     // el DS1307 estaba parado al arrancar: la pila no lo sostuvo
bool horaInternet = false;        // ya se tomó la hora de internet desde que arrancó
volatile bool llegoHora = false;  // la activa el ESP32 cada vez que recibe la hora
bool racionPedida = false;        // la pidió la página; se sirve en loop()
long ultimoMinutoRevisado = -1;
long ultimoMinutoDispensado = -1; // se guarda en memoria: un reinicio no repite la ración
uint32_t ultimaRacion = 0;        // cuándo se sirvió la última (hora de Colombia); 0 = no se sabe
String linea;

// Nube
const char* TEMA_ESTADO    = "comedero/estado";      // placa -> página, se queda guardado en el servidor
const char* TEMA_CONEXION  = "comedero/conexion";    // "1" conectada, "0" la pone el servidor si se cae
const char* TEMA_ORDEN     = "comedero/orden";       // página -> placa
const char* TEMA_RESPUESTA = "comedero/respuesta";   // placa -> página
constexpr uint32_t ORDEN_VENCE_MS = 20000;   // una orden que esperó más (motor ocupado) ya no se cumple
esp_mqtt_client_handle_t nube = nullptr;
QueueHandle_t ordenes = nullptr;
volatile bool nubeConectada = false;
volatile bool publicarYa = false;

// ---------- Página web ----------
const char PAGINA[] PROGMEM = R"HTML(<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Comedero</title>
<style>
*{box-sizing:border-box}
body{font:17px/1.45 system-ui,sans-serif;margin:0;background:#f3f5f1;color:#1d2a22}
main{max-width:460px;margin:auto;padding:20px 16px 40px}
h1{font-size:26px;margin:0 0 12px}
h2{font-size:18px;margin:0 0 12px}
section{background:#fff;border:1px solid #d8ded5;border-radius:12px;padding:16px;margin-bottom:14px}
.dato{display:flex;justify-content:space-between;gap:12px;padding:3px 0}
.fila{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px}
input{font:inherit;padding:9px 10px;min-height:44px;border:1px solid #8b988e;border-radius:8px;background:#fff;color:inherit}
input[type=number]{width:110px}
input[type=time]{flex:1;min-width:0}
button{font:inherit;font-weight:600;min-height:46px;padding:9px 16px;border-radius:8px;border:1px solid #23633f;background:#fff;color:#23633f;cursor:pointer}
button.principal{background:#23633f;color:#fff}
button.ancho{width:100%}
button.quitar{border-color:#8b988e;color:#8a2c1c;font-weight:400}
button:disabled{opacity:.55;cursor:default}
:focus-visible{outline:3px solid #e0a021;outline-offset:2px}
.nota{color:#54625a;font-size:15px;margin:0 0 12px}
.alerta{background:#fdecd2;border:1px solid #d08a1c;border-radius:8px;padding:10px 12px;margin:10px 0 0}
#aviso{min-height:26px;margin:10px 0 0;font-weight:600}
#aviso.mal{color:#a32914}
[hidden]{display:none!important}
</style></head><body><main>
<h1>Comedero</h1>
<section>
<div class="dato"><span>Hora</span><b id="hora">…</b></div>
<div class="dato"><span>Tomada de</span><b id="origen">…</b></div>
<div class="dato"><span>Próxima ración</span><b id="proxima">…</b></div>
<div class="dato"><span>Última ración</span><b id="ultima">…</b></div>
<p class="alerta" id="alerta" hidden></p>
</section>
<form id="f">
<section>
<h2>Ración</h2>
<label class="fila">Vueltas adelante<input type="number" id="adelante" min="0" max="3" step="0.05" required></label>
<label class="fila">Vueltas atrás<input type="number" id="atras" min="0" max="3" step="0.05" required></label>
<label class="fila">Velocidad (rpm)<input type="number" id="rpm" min="5" max="30" step="1" required></label>
</section>
<section>
<h2>Horas de cada día</h2>
<p class="nota" id="vacio" hidden>Sin horas, el comedero no dispensa solo.</p>
<div id="horas"></div>
<button type="button" class="ancho" id="agregar">Agregar una hora</button>
</section>
<button class="principal ancho" id="guardar" disabled>Guardar cambios</button>
<p id="aviso" role="status"></p>
</form>
<section>
<h2>Probar</h2>
<p class="nota">Sirve una ración ahora mismo, con los valores que estén guardados.</p>
<button type="button" class="ancho" id="dispensar">Dispensar ahora</button>
</section>
</main>
<script>
const $ = id => document.getElementById(id);
const MAX = 12;
const avisar = (t, mal) => { $('aviso').textContent = t; $('aviso').className = mal ? 'mal' : ''; }
const revisarHoras = () => {
  const n = $('horas').children.length;
  $('vacio').hidden = n > 0;
  $('agregar').disabled = n >= MAX;
}
const agregarHora = (v) => {
  const d = document.createElement('div'); d.className = 'fila';
  const i = document.createElement('input'); i.type = 'time'; i.required = true; i.value = v;
  i.setAttribute('aria-label', 'Hora de la ración');
  const b = document.createElement('button'); b.type = 'button'; b.className = 'quitar'; b.textContent = 'Quitar';
  b.onclick = () => { d.remove(); revisarHoras(); avisar('Cambios sin guardar.'); };
  d.append(i, b); $('horas').append(d); revisarHoras();
  return i;
}
const pintarEstado = (e) => {
  $('hora').textContent = e.hora;
  $('origen').textContent = e.origen;
  $('proxima').textContent = e.proxima;
  $('ultima').textContent = e.ultima;
  $('alerta').textContent = e.alerta;
  $('alerta').hidden = !e.alerta;
}
const pintarConfig = (e) => {
  for (const k of ['adelante', 'atras', 'rpm']) $(k).value = e[k];
  $('horas').textContent = '';
  e.horas.forEach(agregarHora); revisarHoras();
  $('guardar').disabled = false;
}
const pedir = async (ruta, datos) => {
  const r = await fetch(ruta, datos ? { method: 'POST', headers: { 'X-Comedero': '1' }, body: new URLSearchParams(datos) } : {});
  if (!r.ok) throw new Error(await r.text());
  return r.json();
}
const fallo = (e) => {
  avisar(e instanceof TypeError ? 'No hay conexión con el comedero.' : e.message, true);
}
let cargado = false, ocupado = false;
const refrescar = async () => {
  if (ocupado) return;
  ocupado = true;
  try {
    const e = await pedir('/estado');
    pintarEstado(e);
    if (!cargado) { pintarConfig(e); cargado = true; }
  } catch (x) { $('hora').textContent = 'sin conexión'; }
  ocupado = false;
}
$('f').oninput = () => avisar('Cambios sin guardar.');
$('agregar').onclick = () => { agregarHora('').focus(); avisar('Cambios sin guardar.'); };
$('f').onsubmit = async ev => {
  ev.preventDefault();
  $('guardar').disabled = true; avisar('Guardando…');
  try {
    const horas = [...document.querySelectorAll('#horas input')].map(i => i.value).join(',');
    const e = await pedir('/guardar', { adelante: $('adelante').value, atras: $('atras').value, rpm: $('rpm').value, horas });
    pintarEstado(e); pintarConfig(e); avisar('Guardado.');
  } catch (x) { fallo(x); }
  $('guardar').disabled = false;
};
$('dispensar').onclick = async () => {
  const b = $('dispensar');
  b.disabled = true; b.textContent = 'Dispensando…';
  try {
    await pedir('/dispensar', { ahora: 1 });
    await new Promise(r => setTimeout(r, 500));
    await pedir('/estado');               // el comedero contesta cuando termina de girar
    b.textContent = 'Listo';
  } catch (x) { b.textContent = 'No se pudo, revisa la conexión'; }
  setTimeout(() => { b.disabled = false; b.textContent = 'Dispensar ahora'; }, 2000);
};
refrescar(); setInterval(refrescar, 5000);
</script></body></html>)HTML";

// ---------- Textos ----------
String texto(const DateTime& t) {
  char b[24];
  snprintf(b, sizeof(b), "%04d-%02d-%02d %02d:%02d:%02d", t.year(), t.month(), t.day(), t.hour(), t.minute(), t.second());
  return String(b);
}

String hhmm(int minutos) {
  char b[12];
  snprintf(b, sizeof(b), "%02d:%02d", minutos / 60, minutos % 60);
  return String(b);
}

String proxima(const DateTime& t) {
  if (cfg.n == 0) return "sin horas";
  int ahora = t.hour() * 60 + t.minute();
  for (int i = 0; i < cfg.n; i++)
    if (cfg.horas[i] > ahora) return hhmm(cfg.horas[i]);
  return hhmm(cfg.horas[0]) + " (mañana)";
}

// ---------- Hora ----------
// Hora de Colombia: la de internet si ya llegó; si no, la del DS1307. Devuelve false si no hay ninguna.
bool leerHora(DateTime& t) {
  if (horaInternet) {
    t = DateTime((uint32_t)(time(nullptr) + UTC_COLOMBIA));
    return true;
  }
  if (!hayRtc || !rtc.isrunning()) return false;
  t = rtc.now();
  return t.isValid() && t.year() >= 2026;   // un reloj sin pila vuelve al año 2000
}

void avisoHora(struct timeval*) { llegoHora = true; }

// Cuando llega la hora de internet, corrige también el DS1307.
void atenderHora() {
  if (!llegoHora) return;
  llegoHora = false;
  bool primera = !horaInternet;
  horaInternet = true;
  DateTime t;
  leerHora(t);
  if (hayRtc) rtc.adjust(t);
  if (primera) Serial.println("Hora tomada de internet: " + texto(t) + " | próxima ración: " + proxima(t));
}

bool hayNube() { return strcmp(NUBE_SERVIDOR, "TU_SERVIDOR") != 0; }

String direccion() {
  if (WiFi.status() != WL_CONNECTED) return "sin Wi-Fi";
  return "http://" + WiFi.localIP().toString() + "  o  http://" + NOMBRE_WEB + ".local";
}

void info() {
  DateTime t;
  if (leerHora(t)) Serial.println("Hora: " + texto(t) + (horaInternet ? " (internet)" : " (reloj DS1307)") + " | próxima ración: " + proxima(t));
  else Serial.println("Todavía sin hora: se tomará de internet al conectar el Wi-Fi.");
  Serial.println("Ración: " + String(cfg.adelante, 2) + " vueltas adelante, " + String(cfg.atras, 2) + " atrás, a " + String(cfg.rpm, 0) + " rpm");
  Serial.println("Página: " + direccion());
  Serial.println(String("Nube: ") + (!hayNube() ? "sin configurar" : nubeConectada ? "conectada" : "sin conexión"));
}

// ---------- Motor ----------
void girar(float vueltas, bool adelante) {
  long pasos = lroundf(vueltas * PASOS_VUELTA);
  uint32_t us = (uint32_t)(60.0e6 / (cfg.rpm * PASOS_VUELTA));
  digitalWrite(PIN_DIR, adelante ? HIGH : LOW);
  delayMicroseconds(5);
  for (long i = 0; i < pasos; i++) {
    digitalWrite(PIN_STEP, HIGH);
    delayMicroseconds(3);
    digitalWrite(PIN_STEP, LOW);
    delayMicroseconds(us);            // hasta 30 rpm no hace falta arranque suave
  }
}

void dispensar() {
  digitalWrite(PIN_EN, LOW);          // motor con fuerza
  delay(5);
  girar(cfg.adelante, true);
  delay(200);
  girar(cfg.atras, false);
  digitalWrite(PIN_EN, HIGH);         // motor libre entre raciones (no se calienta)
  DateTime t;
  ultimaRacion = leerHora(t) ? t.unixtime() : 0;
  memoria.putULong("servida", ultimaRacion);
  publicarYa = true;
}

// ---------- Configuración guardada ----------
void cargarConfig() {
  memoria.begin("comedero", false);
  Config c;
  if (memoria.getBytesLength("cfg") == sizeof(c)) {
    memoria.getBytes("cfg", &c, sizeof(c));
    cfg = c;
  }
  ultimoMinutoDispensado = memoria.getLong("ultima", -1);
  ultimaRacion = memoria.getULong("servida", 0);
}

// "06:00,11:00" -> c.horas, ordenadas y sin repetidas. Devuelve false si algo no es una hora.
bool leerHoras(const String& s, Config& c) {
  c.n = 0;
  int ini = 0;
  while (ini < (int)s.length()) {
    int fin = s.indexOf(',', ini);
    if (fin < 0) fin = s.length();
    int h, m;
    if (sscanf(s.substring(ini, fin).c_str(), "%d:%d", &h, &m) != 2) return false;
    if (h < 0 || h > 23 || m < 0 || m > 59) return false;
    int v = h * 60 + m, p = 0;
    while (p < c.n && c.horas[p] < v) p++;
    if (p == c.n || c.horas[p] != v) {
      if (c.n == MAX_HORAS) return false;
      for (int k = c.n; k > p; k--) c.horas[k] = c.horas[k - 1];
      c.horas[p] = v;
      c.n++;
    }
    ini = fin + 1;
  }
  return true;
}

// ---------- Wi-Fi y servidor ----------
String estadoJson() {
  String hora = "—", prox = "—", origen = "—", alerta;
  DateTime t;
  if (leerHora(t)) {
    hora = texto(t);
    prox = proxima(t);
    origen = horaInternet ? "internet" : "reloj DS1307";
    if (!hayRtc) alerta = "El reloj DS1307 no responde. Con internet todo funciona, pero tras un corte de luz sin Wi-Fi no habrá hora.";
    else if (relojPerdioHora) alerta = "El reloj DS1307 perdió la hora mientras no tenía corriente: revisa su pila. Con internet la hora se corrige sola.";
  } else alerta = "Todavía no hay hora, así que no se cumplirá el horario. Se tomará de internet en cuanto haya conexión.";
  String j = "{\"hora\":\"" + hora + "\",\"origen\":\"" + origen + "\",\"proxima\":\"" + prox + "\",\"alerta\":\"" + alerta + "\"";
  j += ",\"ultima\":\"" + (ultimaRacion ? texto(DateTime(ultimaRacion)) : String("—")) + "\"";
  j += ",\"adelante\":" + String(cfg.adelante, 2) + ",\"atras\":" + String(cfg.atras, 2) + ",\"rpm\":" + String(cfg.rpm, 0) + ",\"horas\":[";
  for (int i = 0; i < cfg.n; i++) j += (i ? ",\"" : "\"") + hhmm(cfg.horas[i]) + "\"";
  return j + "]}";
}

void enviarEstado() { web.send(200, "application/json", estadoJson()); }

void error400(const char* mensaje) { web.send(400, "text/plain; charset=utf-8", mensaje); }

// Solo se aceptan órdenes enviadas por nuestra página, no por otra web abierta en el navegador.
bool desdeLaPagina() {
  if (web.header("X-Comedero") == "1") return true;
  web.send(403, "text/plain", "No permitido");
  return false;
}

// Revisa y guarda una configuración nueva. Devuelve nullptr si quedó guardada, o qué está mal.
const char* aplicarConfig(const String& adelante, const String& atras, const String& rpm, const String& horas) {
  Config c = cfg;
  c.adelante = adelante.toFloat();
  c.atras = atras.toFloat();
  c.rpm = roundf(rpm.toFloat());
  if (!(c.adelante >= 0 && c.adelante <= MAX_VUELTAS && c.atras >= 0 && c.atras <= MAX_VUELTAS)) return "Las vueltas van de 0 a 3.";
  if (c.adelante == 0 && c.atras == 0) return "La ración no puede ser de 0 vueltas.";
  if (!(c.rpm >= MIN_RPM && c.rpm <= MAX_RPM)) return "La velocidad va de 5 a 30 rpm.";
  if (!leerHoras(horas, c)) return "Revisa las horas: hay alguna mal escrita o son más de 12.";
  if (memoria.putBytes("cfg", &c, sizeof(c)) != sizeof(c)) return "No se pudo guardar en la memoria de la placa.";
  cfg = c;
  publicarYa = true;
  Serial.println("Configuración nueva guardada desde la página:");
  info();
  return nullptr;
}

void guardar() {
  if (!desdeLaPagina()) return;
  const char* mal = aplicarConfig(web.arg("adelante"), web.arg("atras"), web.arg("rpm"), web.arg("horas"));
  if (mal) return error400(mal);
  enviarEstado();
}

// ---------- Nube ----------
// Todo va cifrado (TLS) y la placa comprueba el certificado del servidor.
// La conexión corre en su propia tarea: aunque la nube falle, el horario no se detiene.
void publicar(const char* tema, const String& mensaje, bool guardado) {
  if (nubeConectada) esp_mqtt_client_enqueue(nube, tema, mensaje.c_str(), mensaje.length(), 0, guardado, true);
}

// Corre en la tarea de la nube: aquí solo se anota lo que llega; el trabajo se hace en loop().
void eventoNube(void*, esp_event_base_t, int32_t id, void* datos) {
  auto* e = (esp_mqtt_event_handle_t)datos;
  if (id == MQTT_EVENT_CONNECTED) {
    esp_mqtt_client_subscribe_single(nube, TEMA_ORDEN, 0);
    esp_mqtt_client_enqueue(nube, TEMA_CONEXION, "1", 1, 1, true, true);
    nubeConectada = true;
    publicarYa = true;
    Serial.println("Nube conectada: ya se puede usar la página remota.");
  } else if (id == MQTT_EVENT_DISCONNECTED) {
    if (nubeConectada) Serial.println("Se perdió la nube, reintentando. El horario sigue funcionando.");
    nubeConectada = false;
  } else if (id == MQTT_EVENT_ERROR) {
    if (e->error_handle->error_type == MQTT_ERROR_TYPE_CONNECTION_REFUSED)
      Serial.println("La nube rechazó la conexión: revisa NUBE_SERVIDOR, NUBE_USUARIO y NUBE_CLAVE.");
    else Serial.println("No se pudo hablar con la nube. Revisa NUBE_SERVIDOR y que haya internet.");
  } else if (id == MQTT_EVENT_DATA) {
    // e->retain: una orden guardada en el servidor se repetiría en cada reconexión, así que no se acepta.
    Orden o;
    if (e->retain || e->data_len != e->total_data_len || e->data_len >= (int)sizeof(o.texto)) return;
    o.llegada = millis();
    memcpy(o.texto, e->data, e->data_len);
    o.texto[e->data_len] = 0;
    xQueueSend(ordenes, &o, 0);
  }
}

// Se llama una vez, con el Wi-Fi ya conectado. Después se reconecta sola.
void iniciarNube() {
  if (!hayNube()) return;
  static String uri = String("mqtts://") + NUBE_SERVIDOR + ":8883";
  static String cliente = "comedero-" + WiFi.macAddress();
  ordenes = xQueueCreate(4, sizeof(Orden));
  esp_mqtt_client_config_t c = {};
  c.broker.address.uri = uri.c_str();
  c.broker.verification.crt_bundle_attach = esp_crt_bundle_attach;
  c.credentials.client_id = cliente.c_str();
  c.credentials.username = NUBE_USUARIO;
  c.credentials.authentication.password = NUBE_CLAVE;
  c.session.keepalive = 60;
  c.session.last_will.topic = TEMA_CONEXION;
  c.session.last_will.msg = "0";
  c.session.last_will.msg_len = 1;
  c.session.last_will.qos = 1;
  c.session.last_will.retain = true;
  c.buffer.size = 2048;
  nube = esp_mqtt_client_init(&c);
  if (!ordenes || !nube) { Serial.println("ERROR: no se pudo preparar la nube."); return; }
  esp_mqtt_client_register_event(nube, MQTT_EVENT_ANY, eventoNube, nullptr);
  esp_mqtt_client_start(nube);
}

// "id=7&accion=guardar&rpm=10" , "rpm" -> "10"
String campo(const String& t, const char* nombre) {
  String busca = String("&") + nombre + "=", todo = "&" + t;
  int i = todo.indexOf(busca);
  if (i < 0) return "";
  i += busca.length();
  int f = todo.indexOf('&', i);
  return f < 0 ? todo.substring(i) : todo.substring(i, f);
}

void responder(const String& id, const char* fase, const char* mensaje = "") {
  publicar(TEMA_RESPUESTA, "{\"id\":\"" + id + "\",\"fase\":\"" + fase + "\",\"texto\":\"" + mensaje + "\"}", false);
}

void cumplirOrden(const Orden& o) {
  String t = o.texto, id = campo(t, "id"), accion = campo(t, "accion");
  if (!id.length() || id.length() > 16) return;
  for (unsigned i = 0; i < id.length(); i++) if (!isalnum((unsigned char)id[i])) return;
  if (millis() - o.llegada > ORDEN_VENCE_MS) return responder(id, "error", "El comedero estaba ocupado y no cumplió la orden.");
  if (accion == "dispensar") {
    responder(id, "recibida");
    Serial.println("Ración pedida desde la página remota...");
    dispensar();
    Serial.println("  listo.");
    responder(id, "lista");
  } else if (accion == "guardar") {
    const char* mal = aplicarConfig(campo(t, "adelante"), campo(t, "atras"), campo(t, "rpm"), campo(t, "horas"));
    responder(id, mal ? "error" : "lista", mal ? mal : "");
  } else responder(id, "error", "Orden desconocida.");
}

void atenderNube() {
  if (!nube) return;
  Orden o;
  if (xQueueReceive(ordenes, &o, 0) == pdTRUE) cumplirOrden(o);
  static uint32_t ultimo = 0;
  if (nubeConectada && (publicarYa || millis() - ultimo > 60000)) {
    publicarYa = false;
    ultimo = millis();
    publicar(TEMA_ESTADO, estadoJson(), true);
  }
}

void iniciarWeb() {
  static const char* cabeceras[] = { "X-Comedero" };
  web.collectHeaders(cabeceras, 1);
  web.on("/", HTTP_GET, []() { web.send_P(200, "text/html; charset=utf-8", PAGINA); });
  web.on("/estado", HTTP_GET, enviarEstado);
  web.on("/guardar", HTTP_POST, guardar);
  web.on("/dispensar", HTTP_POST, []() {
    if (!desdeLaPagina()) return;
    racionPedida = true;
    web.send(200, "application/json", "{}");
  });
  web.onNotFound([]() { web.send(404, "text/plain", "No existe"); });
}

// Se llama todo el tiempo: avisa al conectar y reintenta cada 30 s si no hay Wi-Fi. Nunca se queda esperando.
void atenderWifi() {
  static bool conectado = false, servidorListo = false;
  static uint32_t intento = 0;
  bool ahora = WiFi.status() == WL_CONNECTED;
  if (ahora && !conectado) {
    if (!servidorListo) {             // solo la primera vez
      MDNS.begin(NOMBRE_WEB);
      MDNS.addService("http", "tcp", 80);
      web.begin();
      iniciarNube();
      servidorListo = true;
    }
    configTime(0, 0, "pool.ntp.org", "time.google.com");   // pide la hora ya; luego se repite sola cada hora
    Serial.println("Wi-Fi conectado. Abre la página: " + direccion());
  }
  if (!ahora && conectado) Serial.println("Se perdió el Wi-Fi. El horario sigue funcionando.");
  if (ahora) intento = millis();
  else if (millis() - intento > 30000) {
    intento = millis();
    Serial.println("Sin Wi-Fi, reintentando. Revisa el nombre, la clave y que la red sea de 2,4 GHz.");
    WiFi.disconnect();
    WiFi.begin(WIFI_NOMBRE, WIFI_CLAVE);
  }
  conectado = ahora;
  if (servidorListo) web.handleClient();
}

// ---------- Consola serie ----------
void comando(String l) {
  l.trim();
  if (!l.length()) return;
  if (l.startsWith("h ")) {
    int a, m, d, hh, mm, ss;
    if (horaInternet) Serial.println("No hace falta: la hora ya viene de internet.");
    else if (!hayRtc) Serial.println("El reloj DS1307 no responde.");
    else if (sscanf(l.c_str() + 2, "%d-%d-%d %d:%d:%d", &a, &m, &d, &hh, &mm, &ss) == 6) {
      rtc.adjust(DateTime(a, m, d, hh, mm, ss));
      Serial.println("Hora guardada.");
      info();
    } else Serial.println("Uso: h 2026-12-21 14:36:00");
  } else if (l == "d") {
    Serial.println("Dispensando una ración...");
    dispensar();
    Serial.println("  listo.");
  } else if (l == "i") info();
  else Serial.println("Comandos: h AAAA-MM-DD hh:mm:ss | d | i");
}

// ---------- Horario ----------
void revisarHorario() {
  DateTime t;
  if (!leerHora(t)) return;
  long minuto = (long)(t.unixtime() / 60);
  // Repasa también los minutos que pasaron mientras el motor giraba, para no saltarse una ración.
  long desde = ultimoMinutoRevisado + 1;
  if (ultimoMinutoRevisado < 0 || minuto < ultimoMinutoRevisado || minuto - ultimoMinutoRevisado > 5) desde = minuto;
  ultimoMinutoRevisado = minuto;
  for (long m = desde; m <= minuto; m++) {
    for (int i = 0; i < cfg.n; i++) {
      if (m % 1440 != cfg.horas[i] || m == ultimoMinutoDispensado) continue;
      ultimoMinutoDispensado = m;
      memoria.putLong("ultima", m);
      Serial.println(texto(t) + "  Ración programada...");
      dispensar();
      Serial.println("  listo. Próxima: " + proxima(t));
    }
  }
}

void setup() {
  pinMode(PIN_EN, OUTPUT);  digitalWrite(PIN_EN, HIGH);
  pinMode(PIN_STEP, OUTPUT); digitalWrite(PIN_STEP, LOW);
  pinMode(PIN_DIR, OUTPUT);
  Serial.begin(115200);
  delay(500);
  Serial.println("\n== Dispensador con horario y página web ==");
  cargarConfig();
  Wire.begin(PIN_SDA, PIN_SCL);
  hayRtc = rtc.begin();
  if (!hayRtc) Serial.println("ERROR: el reloj no responde. Revisa SDA 21, SCL 22, VCC 5 V y GND.");
  relojPerdioHora = hayRtc && !rtc.isrunning();
  if (relojPerdioHora) Serial.println("AVISO: el reloj DS1307 está parado. Revisa su pila; la hora se tomará de internet.");
  sntp_set_time_sync_notification_cb(avisoHora);
  WiFi.mode(WIFI_STA);
  WiFi.setHostname(NOMBRE_WEB);
  WiFi.begin(WIFI_NOMBRE, WIFI_CLAVE);
  iniciarWeb();
  info();
  Serial.println("Conectando a la red \"" + String(WIFI_NOMBRE) + "\"...");
  Serial.println("Comandos: h AAAA-MM-DD hh:mm:ss | d | i");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { comando(linea); linea = ""; }
    else linea += c;
  }

  atenderWifi();
  atenderHora();
  atenderNube();

  if (racionPedida) {
    racionPedida = false;
    delay(100);                       // deja salir la respuesta de la página
    Serial.println("Ración pedida desde la página...");
    dispensar();
    Serial.println("  listo.");
  }

  static uint32_t ultimo = 0;
  if (millis() - ultimo < 1000) return;
  ultimo = millis();
  revisarHorario();
}
