// Reloj de tiempo real: DS1307 o DS3231, según RELOJ_DS1307 (en platformio.ini).
// Las dos variantes se usan igual: begin(), now(), adjust() y lostPower().
#pragma once
#include <RTClib.h>

#ifndef RELOJ_DS1307
#define RELOJ_DS1307 0
#endif

#if RELOJ_DS1307
// El DS1307 no tiene lostPower(): cuando pierde la hora se queda parado.
class Reloj : public RTC_DS1307 {
 public:
  bool lostPower() { return !isrunning(); }
};
constexpr const char* NOMBRE_RELOJ = "DS1307";
#else
using Reloj = RTC_DS3231;
constexpr const char* NOMBRE_RELOJ = "DS3231";
#endif
