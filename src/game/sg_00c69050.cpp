#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ot_00c69050 { bool b; void* sb; }; struct Io_00c69050 { char p[16]; u32 fl; };
extern "C" int sprintf_00c69050(char* s, const char* f, ...) __asm__("fn_00bc8890");
Ot_00c69050 ip_00c69050(const void* t, Ot_00c69050 d, Io_00c69050& io, char fill, char* s, u32 n) __asm__("fn_00c682a0");
extern "C" Ot_00c69050 fn_00c69050(const void* t, Ot_00c69050 d, Io_00c69050& io, char fill, u32 v) {
  char ac[64]; int n; u32 fl = io.fl;
  if ((fl & 0xe00) == 0x400) { if (fl & 8) n = sprintf_00c69050(ac, "%#lo", v); else n = sprintf_00c69050(ac, "%lo", v); }
  else if ((fl & 0xe00) == 0x800) {
    if (fl & 4) { if (fl & 8) n = sprintf_00c69050(ac, "%#lX", v); else n = sprintf_00c69050(ac, "%lX", v); }
    else { if (fl & 8) n = sprintf_00c69050(ac, "%#lx", v); else n = sprintf_00c69050(ac, "%lx", v); } }
  else { n = sprintf_00c69050(ac, "%lu", v); }
  return ip_00c69050(t, d, io, fill, ac, n);
}
// as .fn_00c69050 00c69050
