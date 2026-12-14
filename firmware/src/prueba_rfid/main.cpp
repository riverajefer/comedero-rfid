// Prueba aislada del lector RFID RDM6300 (125 kHz, EM4100).
// Solo necesita el ESP32 y el lector: sin LEDs, botones, motor ni tapa.
//
// Conexión (protoboard):
//   RDM6300 +5V  -> fuente de 5 V aparte (por VIN pueden llegar solo ~4 V)
//   GND de la fuente unido al GND del ESP32
//   RDM6300 GND  -> GND del ESP32
//   RDM6300 TX   -> resistencia 10k -> GPIO16
//   GPIO16       -> resistencia 20k -> GND   (divisor: baja 5 V a 3,3 V)
//   RDM6300 RX   -> sin conectar
//   ANT1 / ANT2  -> antena del kit (sin polaridad)
//
// Monitor serie a 115200 baudios. Comandos: r = ver bytes crudos (on/off), e = estadísticas.
#include <Arduino.h>

constexpr int PIN_RF_RX = 16;          // mismo pin que el comedero (pines.h)
constexpr uint32_t REPETICION_MS = 1000;  // no repetir la misma chapita antes de 1 s

HardwareSerial& rfid = Serial2;

uint8_t buf[12];
size_t n = 0;
bool enTrama = false;
bool verCrudo = false;

uint32_t bytesRecibidos = 0, tramasOk = 0, tramasMal = 0;
uint64_t ultimo = 0;
uint32_t ultimoMs = 0;
uint32_t ultimoAviso = 0;

int hexVal(uint8_t c) {
  if (c >= '0' && c <= '9') return c - '0';
  if (c >= 'A' && c <= 'F') return c - 'A' + 10;
  if (c >= 'a' && c <= 'f') return c - 'a' + 10;
  return -1;
}

// Trama: 0x02 + 10 hex de datos + 2 hex de checksum + 0x03. Checksum = XOR de los 5 bytes.
bool decodificar(uint64_t& tag, uint8_t& version, uint32_t& numero) {
  if (n != 12) return false;
  uint8_t b[6];
  for (int i = 0; i < 6; i++) {
    int h = hexVal(buf[2 * i]), l = hexVal(buf[2 * i + 1]);
    if (h < 0 || l < 0) return false;
    b[i] = (h << 4) | l;
  }
  uint8_t x = 0;
  for (int i = 0; i < 5; i++) x ^= b[i];
  if (x != b[5]) return false;
  tag = 0;
  for (int i = 0; i < 5; i++) tag = (tag << 8) | b[i];
  version = b[0];
  numero = ((uint32_t)b[1] << 24) | ((uint32_t)b[2] << 16) | ((uint32_t)b[3] << 8) | b[4];
  return true;
}

void procesarTrama() {
  uint64_t tag;
  uint8_t version;
  uint32_t numero;
  if (!decodificar(tag, version, numero)) {
    tramasMal++;
    Serial.println("  (trama con error de checksum o formato)");
    return;
  }
  tramasOk++;
  uint32_t ahora = millis();
  bool repetida = (tag == ultimo && ahora - ultimoMs < REPETICION_MS);
  ultimo = tag;
  ultimoMs = ahora;
  if (repetida) return;  // el lector repite la trama mientras la chapita está cerca

  // HEX: los 10 caracteres del chip. DEC: el número que suele venir impreso en la chapita.
  Serial.printf("[%8lu ms] Chapita: %02X%08lX   (decimal %010lu)\n",
                (unsigned long)ahora, version, (unsigned long)numero, (unsigned long)numero);
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("== Prueba del lector RFID RDM6300 ==");
  rfid.begin(9600, SERIAL_8N1, PIN_RF_RX, -1);  // solo recepción
  Serial.printf("Escuchando en GPIO%d a 9600 baudios. Acerca una chapita a la antena.\n", PIN_RF_RX);
  Serial.println("Comandos: r = bytes crudos on/off, e = estadísticas");
}

void loop() {
  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'r') {
      verCrudo = !verCrudo;
      Serial.printf("Bytes crudos: %s\n", verCrudo ? "ON" : "OFF");
    } else if (c == 'e') {
      Serial.printf("Bytes recibidos: %lu  tramas OK: %lu  tramas con error: %lu\n",
                    (unsigned long)bytesRecibidos, (unsigned long)tramasOk, (unsigned long)tramasMal);
    }
  }

  while (rfid.available()) {
    uint8_t b = rfid.read();
    bytesRecibidos++;
    if (verCrudo) Serial.printf("%02X ", b);

    if (b == 0x02) { n = 0; enTrama = true; continue; }
    if (!enTrama) continue;
    if (b == 0x03) {
      enTrama = false;
      if (verCrudo) Serial.println();
      procesarTrama();
      continue;
    }
    if (n < sizeof(buf)) buf[n++] = b;
    else { enTrama = false; tramasMal++; }
  }

  // Aviso cada 10 s mientras no haya llegado ni un byte: ayuda a ver si es cableado.
  if (bytesRecibidos == 0 && millis() - ultimoAviso > 10000) {
    ultimoAviso = millis();
    Serial.println("... sin datos del lector todavía (¿chapita cerca? ¿TX al GPIO16? ¿5V y GND?)");
  }
}
