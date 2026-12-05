// Lista de chapitas autorizadas, guardada en la memoria flash (Preferences).
#pragma once
#include <Preferences.h>

class Chapitas {
 public:
  static constexpr int MAX = 8;

  void begin() {
    p_.begin("chapitas", false);
    n_ = p_.getBytes("lista", lista_, sizeof(lista_)) / sizeof(uint64_t);
  }
  int cantidad() const { return n_; }
  uint64_t en(int i) const { return lista_[i]; }

  bool autorizada(uint64_t t) const {
    for (int i = 0; i < n_; i++) if (lista_[i] == t) return true;
    return false;
  }
  // Devuelve false si ya estaba o si la lista está llena.
  bool agregar(uint64_t t) {
    if (autorizada(t) || n_ >= MAX) return false;
    lista_[n_++] = t;
    guardar();
    return true;
  }
  bool quitar(uint64_t t) {
    for (int i = 0; i < n_; i++)
      if (lista_[i] == t) { lista_[i] = lista_[--n_]; guardar(); return true; }
    return false;
  }
  void borrarTodas() { n_ = 0; guardar(); }

 private:
  void guardar() { p_.putBytes("lista", lista_, n_ * sizeof(uint64_t)); }
  Preferences p_;
  uint64_t lista_[MAX];
  int n_ = 0;
};
