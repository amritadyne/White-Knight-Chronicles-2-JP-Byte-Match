#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ot { bool b; void* sb; }; struct Io { char p[16]; u32 fl; };
extern "C" int sprintf_0103cf40(char* s, const char* f, ...) __asm__("fn_00b98e08");
Ot ip_0103cf40(const void* t, Ot d, Io& io, u16 fill, char* s, u32 n) __asm__("fn_0103c018");
extern "C" Ot fn_0103cf40(const void* t, Ot d, Io& io, u16 fill, int v) {
  char ac[64]; int n; u32 fl = io.fl;
  if ((fl & 0xe00) == 0x400) { if (fl & 8) n = sprintf_0103cf40(ac, "%#lo", v); else n = sprintf_0103cf40(ac, "%lo", v); }
  else if ((fl & 0xe00) == 0x800) {
    if (fl & 4) { if (fl & 8) n = sprintf_0103cf40(ac, "%#lX", v); else n = sprintf_0103cf40(ac, "%lX", v); }
    else { if (fl & 8) n = sprintf_0103cf40(ac, "%#lx", v); else n = sprintf_0103cf40(ac, "%lx", v); } }
  else { if (fl & 32) n = sprintf_0103cf40(ac, "%+ld", v); else n = sprintf_0103cf40(ac, "%ld", v); }
  return ip_0103cf40(t, d, io, fill, ac, n);
}
