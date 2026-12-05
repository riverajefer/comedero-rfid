// Firmware completo del comedero (fases 7 y 8). Estado compartido entre archivos.
#pragma once
#include <Arduino.h>
#include "chapitas.h"
#include "rdm6300.h"

#ifndef CON_TAPA
#define CON_TAPA 0
#endif

// Zona horaria POSIX. Colombia es UTC-5 sin horario de verano.
constexpr const char* ZONA_HORARIA = "<-05>5";
constexpr float RACION_BOTON_G = 20;     // ración del botón RACIÓN
constexpr float MAX_PENDIENTE_G = 100;   // tope de gramos acumulados sin servir
constexpr int TOLVA_BAJA_PCT = 15;
constexpr int MAX_HORARIOS = 6;

struct Horario {
  uint8_t hora, minuto;
  uint16_t gramos;
  bool activo;
};

enum class Estado { REPOSO, LECTURA, COMIENDO, CIERRE };

// Definidos en main.cpp
extern Chapitas chapitas;
extern Horario horarios[MAX_HORARIOS];
extern float pendienteG;
extern Estado estado;
extern int tolvaPct;
extern bool alertaAtasco;
extern uint32_t altaHasta;   // millis() hasta el que la próxima chapita se da de alta

const char* textoEstado(Estado e);
String fechaHora();
bool horaValida();
float pesoActual();
void guardarHorarios();
void registrar(const char* evento, uint64_t tag = 0, float servido = NAN, float comido = NAN, const String& detalle = "");
void racionManual(float g);
void hacerTara();

// Definidos en web.cpp
void webBegin();
void webLoop();
