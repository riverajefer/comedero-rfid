// Lector RDM6300 (125 kHz, EM4100).
// Trama de 14 bytes: 0x02, 10 caracteres hex de datos, 2 de checksum, 0x03.
// Los datos son 5 bytes (versión + 4 de número); el checksum es el XOR de los 5.
#pragma once
#include <Arduino.h>

class Rdm6300 {
 public:
  explicit Rdm6300(HardwareSerial& s) : s_(s) {}

  void begin(int pinRx) { s_.begin(9600, SERIAL_8N1, pinRx, -1); }

  // Devuelve true cuando llega una trama válida y deja el código en 'tag'.
  // El lector repite la trama mientras la chapita está en el campo:
  // aquí se filtra la misma chapita durante 'repeticionMs'.
  bool leer(uint64_t& tag, uint32_t repeticionMs = 1000) {
    while (s_.available()) {
      uint8_t b = s_.read();
      if (b == 0x02) { n_ = 0; enTrama_ = true; continue; }
      if (!enTrama_) continue;
      if (b == 0x03) {
        enTrama_ = false;
        uint64_t t;
        if (n_ == 12 && decodificar(t)) {
          uint32_t ahora = millis();
          bool repetida = (t == ultimo_ && ahora - ultimoMs_ < repeticionMs);
          ultimo_ = t;
          ultimoMs_ = ahora;
          if (!repetida) { tag = t; return true; }
        } else {
          errores_++;
        }
        continue;
      }
      if (n_ < sizeof(buf_)) buf_[n_++] = b; else enTrama_ = false;
    }
    return false;
  }

  // Ms desde la última trama válida (sirve para saber si la chapita sigue ahí).
  uint32_t msDesdeUltima() const { return ultimoMs_ ? millis() - ultimoMs_ : UINT32_MAX; }
  uint64_t ultima() const { return ultimo_; }
  uint32_t errores() const { return errores_; }
  void descartar() { while (s_.available()) s_.read(); enTrama_ = false; }

  static String aTexto(uint64_t tag) {
    char t[11];
    snprintf(t, sizeof(t), "%010llX", (unsigned long long)tag);
    return String(t);
  }

 private:
  static int hex(uint8_t c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
  }
  bool decodificar(uint64_t& t) {
    uint8_t bytes[6];
    for (int i = 0; i < 6; i++) {
      int h = hex(buf_[2 * i]), l = hex(buf_[2 * i + 1]);
      if (h < 0 || l < 0) return false;
      bytes[i] = (h << 4) | l;
    }
    uint8_t x = 0;
    for (int i = 0; i < 5; i++) x ^= bytes[i];
    if (x != bytes[5]) return false;
    t = 0;
    for (int i = 0; i < 5; i++) t = (t << 8) | bytes[i];
    return true;
  }

  HardwareSerial& s_;
  uint8_t buf_[12];
  size_t n_ = 0;
  bool enTrama_ = false;
  uint64_t ultimo_ = 0;
  uint32_t ultimoMs_ = 0, errores_ = 0;
};
