#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ot_00c68e98 { bool b; void* sb; }; struct Io_00c68e98 { char p[16]; u32 fl; };
extern "C" int sprintf_00c68e98(char* s, const char* f, ...) __asm__("fn_00bc8890");
Ot_00c68e98 ip_00c68e98(const void* t, Ot_00c68e98 d, Io_00c68e98& io, char fill, char* s, u32 n) __asm__("fn_00c682a0");
extern "C" Ot_00c68e98 fn_00c68e98(const void* t, Ot_00c68e98 d, Io_00c68e98& io, char fill, long long v) {
  char ac[64]; int n; u32 fl = io.fl;
  if ((fl & 0xe00) == 0x400) { if (fl & 8) n = sprintf_00c68e98(ac, "%#llo", v); else n = sprintf_00c68e98(ac, "%llo", v); }
  else if ((fl & 0xe00) == 0x800) {
    if (fl & 4) { if (fl & 8) n = sprintf_00c68e98(ac, "%#llX", v); else n = sprintf_00c68e98(ac, "%llX", v); }
    else { if (fl & 8) n = sprintf_00c68e98(ac, "%#llx", v); else n = sprintf_00c68e98(ac, "%llx", v); } }
  else { if (fl & 32) n = sprintf_00c68e98(ac, "%+lld", v); else n = sprintf_00c68e98(ac, "%lld", v); }
  return ip_00c68e98(t, d, io, fill, ac, n);
}
// as .fn_00c68e98 00c68e98
