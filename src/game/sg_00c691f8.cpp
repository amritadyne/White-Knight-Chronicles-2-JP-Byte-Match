#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ot_00c691f8 { bool b; void* sb; }; struct Io_00c691f8 { char p[16]; u32 fl; };
extern "C" int sprintf_00c691f8(char* s, const char* f, ...) __asm__("fn_00bc8890");
Ot_00c691f8 ip_00c691f8(const void* t, Ot_00c691f8 d, Io_00c691f8& io, char fill, char* s, u32 n) __asm__("fn_00c682a0");
extern "C" Ot_00c691f8 fn_00c691f8(const void* t, Ot_00c691f8 d, Io_00c691f8& io, char fill, int v) {
  char ac[64]; int n; u32 fl = io.fl;
  if ((fl & 0xe00) == 0x400) { if (fl & 8) n = sprintf_00c691f8(ac, "%#lo", v); else n = sprintf_00c691f8(ac, "%lo", v); }
  else if ((fl & 0xe00) == 0x800) {
    if (fl & 4) { if (fl & 8) n = sprintf_00c691f8(ac, "%#lX", v); else n = sprintf_00c691f8(ac, "%lX", v); }
    else { if (fl & 8) n = sprintf_00c691f8(ac, "%#lx", v); else n = sprintf_00c691f8(ac, "%lx", v); } }
  else { if (fl & 32) n = sprintf_00c691f8(ac, "%+ld", v); else n = sprintf_00c691f8(ac, "%ld", v); }
  return ip_00c691f8(t, d, io, fill, ac, n);
}
// as .fn_00c691f8 00c691f8
