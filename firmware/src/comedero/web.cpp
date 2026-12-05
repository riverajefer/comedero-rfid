// Página web del comedero: estado, horario, chapitas y registro.
// Se abre en http://comedero.local o en la IP que muestra la consola serie.
#include <WebServer.h>
#include <LittleFS.h>
#include "comedero.h"

static WebServer server(80);

static String esc(const String& s) {
  String o;
  for (char c : s) {
    if (c == '<') o += "&lt;";
    else if (c == '>') o += "&gt;";
    else if (c == '&') o += "&amp;";
    else if (c == '"') o += "&quot;";
    else o += c;
  }
  return o;
}

static void volver() {
  server.sendHeader("Location", "/");
  server.send(303);
}

// Últimas n líneas del registro, la más reciente primero.
static String ultimasLineas(int n) {
  File f = LittleFS.open("/registro.csv", FILE_READ);
  if (!f) return "";
  // Lee solo el final del archivo (unos 120 bytes por línea).
  size_t desde = f.size() > (size_t)n * 120 ? f.size() - n * 120 : 0;
  f.seek(desde);
  if (desde) f.readStringUntil('\n');  // descarta la línea cortada
  String lineas[60];
  int total = 0;
  while (f.available() && n > 0) {
    lineas[total % n] = f.readStringUntil('\n');
    total++;
  }
  f.close();
  String filas;
  int cuantas = min(total, n);
  for (int i = 0; i < cuantas; i++) {
    String& l = lineas[(total - 1 - i) % n];
    l.trim();
    if (!l.length()) continue;
    filas += "<tr>";
    int ini = 0;
    for (int c = 0; c < 6; c++) {
      int fin = l.indexOf(',', ini);
      String campo = c == 5 || fin < 0 ? l.substring(ini) : l.substring(ini, fin);
      filas += "<td>" + esc(campo) + "</td>";
      if (fin < 0 || c == 5) break;
      ini = fin + 1;
    }
    filas += "</tr>";
  }
  return filas;
}

static const char CSS[] PROGMEM = R"(
body{font:16px/1.5 system-ui,sans-serif;margin:0;background:#f4f2ee;color:#1b1917}
main{max-width:760px;margin:auto;padding:16px}
h1{font-size:26px;margin:8px 0}h2{font-size:19px;margin:24px 0 8px}
.card{background:#fff;border:1px solid #ddd;padding:12px 14px;margin:8px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}
.grid div{background:#fff;border:1px solid #ddd;padding:10px}
.grid b{display:block;font-size:22px}
.alerta{background:#fde8e4;border-color:#c8371e}
table{border-collapse:collapse;width:100%;font-size:14px;background:#fff}
td,th{border-bottom:1px solid #e3e0da;padding:6px;text-align:left}
input,button{font:inherit;padding:8px;min-height:40px}
input[type=number]{width:80px}
button{background:#1b1917;color:#fff;border:0;padding:8px 14px;cursor:pointer}
form.inline{display:inline}
)";

static void paginaPrincipal() {
  float peso = pesoActual();
  String h;
  h.reserve(9000);
  h += F("<!DOCTYPE html><html lang=es><head><meta charset=utf-8>"
         "<meta name=viewport content='width=device-width,initial-scale=1'>"
         "<meta http-equiv=refresh content=30><title>Comedero</title><style>");
  h += FPSTR(CSS);
  h += F("</style></head><body><main><h1>Comedero RFID</h1>");

  if (alertaAtasco) h += F("<div class='card alerta'><b>Atasco o tolva vacía.</b> El último dispensado no llegó a los gramos pedidos.</div>");
  if (tolvaPct >= 0 && tolvaPct < TOLVA_BAJA_PCT) h += F("<div class='card alerta'><b>Tolva baja.</b> Rellénala pronto.</div>");
  if (!horaValida()) h += F("<div class='card alerta'><b>Sin hora.</b> Sin hora no se cumple el horario: revisa el Wi-Fi o el DS3231.</div>");

  h += "<div class=grid>";
  h += "<div>Hora<b>" + fechaHora().substring(11, 16) + "</b>" + fechaHora().substring(0, 10) + "</div>";
  h += "<div>Estado<b style='font-size:16px'>" + String(textoEstado(estado)) + "</b></div>";
  h += "<div>Plato<b>" + (std::isnan(peso) ? String("—") : String(peso, 0) + " g") + "</b></div>";
  h += "<div>Tolva<b>" + (tolvaPct < 0 ? String("—") : String(tolvaPct) + " %") + "</b></div>";
  h += "<div>Por servir<b>" + String(pendienteG, 0) + " g</b></div>";
  h += "</div>";

  h += F("<h2>Acciones</h2><div class=card>"
         "<form class=inline method=post action=/racion><input type=number name=g value=20 min=1 max=100> g "
         "<button>Servir ahora</button></form> "
         "<form class=inline method=post action=/tara><button>Tara (plato vacío)</button></form></div>");

  h += F("<h2>Horario de raciones</h2><form method=post action=/horario><table><tr><th>Activa</th><th>Hora</th><th>Gramos</th></tr>");
  for (int i = 0; i < MAX_HORARIOS; i++) {
    const Horario& x = horarios[i];
    char hora[6];
    snprintf(hora, sizeof(hora), "%02d:%02d", x.hora, x.minuto);
    h += "<tr><td><input type=checkbox name=a" + String(i) + (x.activo ? " checked" : "") + "></td>";
    h += "<td><input type=time name=h" + String(i) + " value=" + String(hora) + "></td>";
    h += "<td><input type=number name=g" + String(i) + " min=0 max=100 value=" + String(x.gramos) + "></td></tr>";
  }
  h += F("</table><p><button>Guardar horario</button></p></form>");

  h += F("<h2>Chapitas autorizadas</h2><div class=card>");
  if (!chapitas.cantidad()) h += F("<p>No hay ninguna. Pulsa «Dar de alta» y acerca la chapita al lector.</p>");
  for (int i = 0; i < chapitas.cantidad(); i++) {
    String t = Rdm6300::aTexto(chapitas.en(i));
    h += "<p>" + t + " <form class=inline method=post action=/quitar><input type=hidden name=t value=" + t +
         "><button>Quitar</button></form></p>";
  }
  if (altaHasta && millis() < altaHasta) h += F("<p><b>Modo alta activo:</b> acerca la chapita al lector (30 s).</p>");
  h += F("<form method=post action=/alta><button>Dar de alta una chapita</button></form></div>");

  h += F("<h2>Últimos eventos</h2><p><a href=/registro.csv>Descargar registro completo (CSV)</a></p>"
         "<table><tr><th>Fecha</th><th>Evento</th><th>Chapita</th><th>Servido</th><th>Comido</th><th>Detalle</th></tr>");
  h += ultimasLineas(40);
  h += F("</table></main></body></html>");
  server.send(200, "text/html; charset=utf-8", h);
}

void webBegin() {
  server.on("/", HTTP_GET, paginaPrincipal);

  server.on("/racion", HTTP_POST, []() {
    float g = server.arg("g").toFloat();
    volver();
    if (g >= 1 && g <= 100) racionManual(g);
  });

  server.on("/tara", HTTP_POST, []() {
    if (estado == Estado::REPOSO) hacerTara();
    volver();
  });

  server.on("/horario", HTTP_POST, []() {
    for (int i = 0; i < MAX_HORARIOS; i++) {
      String hhmm = server.arg("h" + String(i));
      Horario& x = horarios[i];
      if (hhmm.length() >= 5) { x.hora = hhmm.substring(0, 2).toInt() % 24; x.minuto = hhmm.substring(3, 5).toInt() % 60; }
      x.gramos = constrain(server.arg("g" + String(i)).toInt(), 0, 100);
      x.activo = server.hasArg("a" + String(i));
    }
    guardarHorarios();
    registrar("horario_cambiado");
    volver();
  });

  server.on("/alta", HTTP_POST, []() {
    altaHasta = millis() + 30000;
    volver();
  });

  server.on("/quitar", HTTP_POST, []() {
    String t = server.arg("t");
    uint64_t v = strtoull(t.c_str(), nullptr, 16);
    if (chapitas.quitar(v)) registrar("baja_chapita", v);
    volver();
  });

  server.on("/registro.csv", HTTP_GET, []() {
    File f = LittleFS.open("/registro.csv", FILE_READ);
    if (!f) { server.send(404, "text/plain", "Registro vacío"); return; }
    server.streamFile(f, "text/csv");
    f.close();
  });

  server.begin();
}

void webLoop() { server.handleClient(); }
