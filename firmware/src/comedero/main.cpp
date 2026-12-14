// Firmware completo del comedero RFID.
//   pio run -e fase7 -t upload   -> sin tapa (el paso de la tapa no hace nada)
//   pio run -e fase8 -t upload   -> con tapa
// Ciclo: reposo -> presencia -> lectura -> (abrir tapa) -> dispensar lo pendiente
//        -> comiendo -> el gato se va -> (cerrar tapa) -> registrar -> reposo
#include <Arduino.h>
#include <WiFi.h>
#include <ESPmDNS.h>
#include <LittleFS.h>
#include <Preferences.h>
#include "reloj.h"
#include <esp_sntp.h>
#include <sys/time.h>
#include <time.h>

#include "comedero.h"
#include "pines.h"
#include "boton.h"
#include "interfaz.h"
#include "bascula.h"
#include "sinfin.h"
#include "dispensador.h"
#include "sensores.h"
#if CON_TAPA
#include "tapa.h"
#endif

#if __has_include("secrets.h")
#include "secrets.h"
#else
#warning "Falta include/secrets.h: el comedero funcionará sin Wi-Fi. Copia secrets.example.h."
#define WIFI_SSID ""
#define WIFI_PASS ""
#endif

// ---------- Estado global ----------
Chapitas chapitas;
Horario horarios[MAX_HORARIOS];
float pendienteG = 0;
Estado estado = Estado::REPOSO;
int tolvaPct = -1;
bool alertaAtasco = false;
uint32_t altaHasta = 0;

static Rdm6300 lector(Serial2);
static Reloj rtc;
static bool hayRtc = false;
static sensores::Presencia presencia;
static sensores::NivelTolva tolva;
static Boton btnFeed(PIN_BTN_FEED), btnSet(PIN_BTN_SET);
static Preferences prefs;

// Datos de la visita en curso
static uint64_t tagVisita = 0;
static bool rechazoRegistrado = false;
static float pesoInicioComida = NAN, servidoVisita = 0;
static uint32_t inicioVisita = 0;
static int16_t ultimoDiaHorario[MAX_HORARIOS];

const char* textoEstado(Estado e) {
  switch (e) {
    case Estado::REPOSO: return "en reposo";
    case Estado::LECTURA: return "leyendo chapita";
    case Estado::COMIENDO: return "el gato está comiendo";
    default: return "cerrando";
  }
}

// ---------- Hora ----------
bool horaValida() { return time(nullptr) > 1735689600; }  // posterior a 2025-01-01

String fechaHora() {
  if (!horaValida()) return "sin hora (" + String(millis() / 1000) + " s)";
  time_t t = time(nullptr);
  struct tm lt;
  localtime_r(&t, &lt);
  char b[20];
  strftime(b, sizeof(b), "%Y-%m-%d %H:%M:%S", &lt);
  return String(b);
}

static void alSincronizarNtp(struct timeval*) {
  if (hayRtc) rtc.adjust(DateTime((uint32_t)time(nullptr)));  // el reloj guarda la hora UTC
  Serial.println("Hora sincronizada por NTP: " + fechaHora());
}

static void iniciarHora() {
  hayRtc = rtc.begin();
  if (hayRtc && !rtc.lostPower()) {
    struct timeval tv = {(time_t)rtc.now().unixtime(), 0};
    settimeofday(&tv, nullptr);
  }
  sntp_set_time_sync_notification_cb(alSincronizarNtp);
  configTzTime(ZONA_HORARIA, "pool.ntp.org", "time.google.com");
  Serial.printf("%s: %s. Hora: %s\n", NOMBRE_RELOJ, hayRtc ? "sí" : "no", fechaHora().c_str());
}

// ---------- Registro en LittleFS ----------
static const char* ARCHIVO = "/registro.csv";

void registrar(const char* evento, uint64_t tag, float servido, float comido, const String& detalle) {
  File f = LittleFS.open(ARCHIVO, FILE_APPEND);
  if (f && f.size() > 100 * 1024) {  // rota a los 100 KB
    f.close();
    LittleFS.remove("/registro.old.csv");
    LittleFS.rename(ARCHIVO, "/registro.old.csv");
    f = LittleFS.open(ARCHIVO, FILE_APPEND);
  }
  String l = fechaHora() + "," + evento + "," + (tag ? Rdm6300::aTexto(tag) : String("")) + "," +
             (std::isnan(servido) ? String("") : String(servido, 1)) + "," +
             (std::isnan(comido) ? String("") : String(comido, 1)) + "," + detalle;
  if (f) { f.println(l); f.close(); }
  Serial.println("[registro] " + l);
}

// ---------- Horario de raciones ----------
static void cargarHorarios() {
  size_t n = prefs.getBytes("horarios", horarios, sizeof(horarios));
  if (n != sizeof(horarios)) {  // valores iniciales: 7:00 y 18:00, 25 g
    memset(horarios, 0, sizeof(horarios));
    horarios[0] = {7, 0, 25, true};
    horarios[1] = {18, 0, 25, true};
  }
  for (auto& d : ultimoDiaHorario) d = -1;
}

void guardarHorarios() { prefs.putBytes("horarios", horarios, sizeof(horarios)); }

static void guardarPendiente() { prefs.putFloat("pendiente", pendienteG); }

static void revisarHorario() {
  if (!horaValida()) return;
  time_t t = time(nullptr);
  struct tm lt;
  localtime_r(&t, &lt);
  for (int i = 0; i < MAX_HORARIOS; i++) {
    Horario& h = horarios[i];
    if (!h.activo || h.gramos == 0) continue;
    if (lt.tm_hour == h.hora && lt.tm_min == h.minuto && ultimoDiaHorario[i] != lt.tm_yday) {
      ultimoDiaHorario[i] = lt.tm_yday;
      pendienteG = min(pendienteG + h.gramos, MAX_PENDIENTE_G);
      guardarPendiente();
      registrar("racion_programada", 0, NAN, NAN, String(h.gramos) + " g pendientes; total " + String(pendienteG, 0));
    }
  }
}

// ---------- Acciones ----------
float pesoActual() { return bascula::gramos(3); }

void hacerTara() {
  bascula::tara();
  registrar("tara");
}

static float servir(float g, uint64_t tag) {
  interfaz::color(interfaz::AZUL);
  auto inf = dispensador::dispensar(g, &Serial);
  if (inf.resultado == dispensador::Resultado::OK) {
    alertaAtasco = false;
    registrar("dispensado", tag, inf.gramos, NAN, String(inf.vueltas, 2) + " vueltas");
  } else {
    alertaAtasco = true;
    registrar("fallo_dispensado", tag, inf.gramos, NAN, dispensador::texto(inf.resultado));
    interfaz::pitido(300, 3);
  }
  return inf.gramos;
}

#if CON_TAPA
static bool obstaculoAlCerrar() {
  presencia.actualizar();
  return presencia.detectadoAhora();
}
#endif

void racionManual(float g) {
  if (estado != Estado::REPOSO) { Serial.println("Ración manual ignorada: hay una visita en curso."); return; }
#if CON_TAPA
  tapa::abrir();
#endif
  servir(g, 0);
#if CON_TAPA
  // Se cierra a los 2 s; si hay alguien delante, se para y vuelve a abrir.
  delay(2000);
  if (tapa::cerrar(obstaculoAlCerrar) == tapa::Resultado::OBSTACULO) tapa::abrir();
#endif
}

// ---------- LEDs de estado ----------
static void actualizarLeds() {
  static uint32_t ultimo = 0;
  if (millis() - ultimo < 500) return;
  ultimo = millis();
  uint32_t c0 = WiFi.status() == WL_CONNECTED ? interfaz::VERDE : interfaz::ROJO;          // Wi-Fi
  uint32_t c1 = estado == Estado::REPOSO ? interfaz::APAGADO : interfaz::AZUL;             // visita
  uint32_t c2 = alertaAtasco ? interfaz::ROJO
              : (tolvaPct >= 0 && tolvaPct < TOLVA_BAJA_PCT) ? interfaz::AMARILLO
              : interfaz::APAGADO;                                                         // avisos
  if (altaHasta && millis() < altaHasta) c0 = c1 = c2 = interfaz::AZUL;
  interfaz::leds.setPixelColor(0, c0);
  interfaz::leds.setPixelColor(1, c1);
  interfaz::leds.setPixelColor(2, c2);
  interfaz::leds.show();
}

// ---------- Máquina de estados ----------
static void cambiar(Estado e) {
  estado = e;
  Serial.printf("[%s] estado: %s\n", fechaHora().c_str(), textoEstado(e));
}

static void finVisita() {
  float comido = NAN;
  float ahora = pesoActual();
  if (!std::isnan(pesoInicioComida) && !std::isnan(ahora)) comido = max(0.0f, pesoInicioComida - ahora);
  registrar("visita", tagVisita, servidoVisita, comido,
            String((millis() - inicioVisita) / 1000) + " s");
  cambiar(Estado::REPOSO);
}

static void maquina() {
  bool presente = presencia.actualizar();
  uint64_t tag = 0;
  bool hayTag = false;
  if (estado != Estado::REPOSO) hayTag = lector.leer(tag, 2000);
  else lector.descartar();  // el lector solo cuenta con presencia

  // Alta de chapitas: SET mantenido o modo alta desde la web
  if (hayTag && (btnSet.pulsado() || (altaHasta && millis() < altaHasta))) {
    if (chapitas.agregar(tag)) { registrar("alta_chapita", tag); interfaz::pitido(60, 3); }
    altaHasta = 0;
    return;
  }

  switch (estado) {
    case Estado::REPOSO:
      if (presente) {
        tagVisita = 0;
        rechazoRegistrado = false;
        servidoVisita = 0;
        pesoInicioComida = NAN;
        inicioVisita = millis();
        lector.descartar();
        cambiar(Estado::LECTURA);
      }
      break;

    case Estado::LECTURA:
      if (!presente) {
        if (!rechazoRegistrado) registrar("visita_sin_lectura", 0, NAN, NAN, String((millis() - inicioVisita) / 1000) + " s");
        cambiar(Estado::REPOSO);
        break;
      }
      if (!hayTag) break;
      if (!chapitas.autorizada(tag)) {
        if (!rechazoRegistrado) { registrar("chapita_rechazada", tag); rechazoRegistrado = true; }
        break;  // la tapa sigue cerrada; sigue escuchando por si llega la buena
      }
      tagVisita = tag;
      interfaz::pitido(40);
#if CON_TAPA
      {
        auto r = tapa::abrir();
        if (r != tapa::Resultado::OK) registrar("fallo_tapa", tag, NAN, NAN, tapa::texto(r));
      }
#endif
      if (pendienteG >= 1) {
        float s = servir(pendienteG, tag);
        servidoVisita = s;
        pendienteG = max(0.0f, pendienteG - s);
        guardarPendiente();
      }
      pesoInicioComida = pesoActual();
      cambiar(Estado::COMIENDO);
      break;

    case Estado::COMIENDO:
      // Relectura: si aparece otra chapita mientras come, se registra.
      if (hayTag && tag != tagVisita) registrar("otra_chapita_comiendo", tag);
      if (!presente) cambiar(Estado::CIERRE);  // 5 s sin presencia (salidaMs)
      break;

    case Estado::CIERRE:
#if CON_TAPA
    {
      auto r = tapa::cerrar(obstaculoAlCerrar);
      if (r == tapa::Resultado::OBSTACULO) {
        registrar("tapa_reabre", tagVisita);
        tapa::abrir();
        cambiar(Estado::COMIENDO);
        break;
      }
      if (r != tapa::Resultado::OK) registrar("fallo_tapa", tagVisita, NAN, NAN, tapa::texto(r));
    }
#endif
      finVisita();
      break;
  }
}

// ---------- Wi-Fi ----------
static void iniciarWifi() {
  if (strlen(WIFI_SSID) == 0) { Serial.println("Sin Wi-Fi configurado."); return; }
  WiFi.mode(WIFI_STA);
  WiFi.setHostname("comedero");
  WiFi.setAutoReconnect(true);
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  Serial.print("Conectando a " WIFI_SSID);
  for (int i = 0; i < 40 && WiFi.status() != WL_CONNECTED; i++) { delay(250); Serial.print("."); }
  Serial.println();
  if (WiFi.status() == WL_CONNECTED) {
    Serial.printf("Wi-Fi OK. Abre http://%s o http://comedero.local\n", WiFi.localIP().toString().c_str());
    MDNS.begin("comedero");
    MDNS.addService("http", "tcp", 80);
  } else {
    Serial.println("No conectó; seguirá intentándolo en segundo plano.");
  }
}

// ---------- setup / loop ----------
void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.printf("== Comedero RFID (%s) ==\n", CON_TAPA ? "con tapa" : "sin tapa");

  interfaz::begin();
  interfaz::color(interfaz::BLANCO);
  btnFeed.begin();
  btnSet.begin();
  pinMode(PIN_HOPPER_REED, INPUT);
  sinfin::begin();
#if CON_TAPA
  tapa::begin();
#endif
  LittleFS.begin(true);
  prefs.begin("comedero", false);
  chapitas.begin();
  cargarHorarios();
  pendienteG = prefs.getFloat("pendiente", 0);
  {
    Preferences p;
    p.begin("sinfin", true);
    sinfin::sentidoNormal = p.getBool("sentido", true);
    p.end();
  }

  lector.begin(PIN_RF_RX);
  if (!bascula::begin()) Serial.println("AVISO: el HX711 no responde.");
  int tof = sensores::begin();
  if (!(tof & 1)) Serial.println("AVISO: falta el sensor de presencia.");
  tolva.begin();
  iniciarHora();
  iniciarWifi();
  webBegin();

#if CON_TAPA
  if (!tapa::cerrada()) { Serial.println("Cerrando la tapa al arrancar..."); tapa::cerrar(); }
#endif
  delay(500);
  presencia.calibrar();
  Serial.printf("Referencia de presencia: %d mm\n", presencia.base());
  tolvaPct = tolva.porcentaje();
  registrar("arranque", 0, NAN, NAN, CON_TAPA ? "con tapa" : "sin tapa");
  interfaz::color(interfaz::APAGADO);
}

void loop() {
  btnFeed.actualizar();
  btnSet.actualizar();
  if (btnFeed.pulsacionCorta()) racionManual(RACION_BOTON_G);
  if (btnSet.pulsacionCorta() && estado == Estado::REPOSO) hacerTara();

  maquina();
  webLoop();
  actualizarLeds();

  static uint32_t ultimoMinuto = 0, ultimaTolva = 0;
  if (millis() - ultimoMinuto > 10000) { ultimoMinuto = millis(); revisarHorario(); }
  if (estado == Estado::REPOSO && millis() - ultimaTolva > 60000) {
    ultimaTolva = millis();
    int antes = tolvaPct;
    tolvaPct = tolva.porcentaje();
    if (tolvaPct >= 0 && tolvaPct < TOLVA_BAJA_PCT && (antes < 0 || antes >= TOLVA_BAJA_PCT))
      registrar("tolva_baja", 0, NAN, NAN, String(tolvaPct) + " %");
  }
}
