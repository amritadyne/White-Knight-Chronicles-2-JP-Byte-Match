#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ot_00c68d08 { bool b; void* sb; }; struct Io_00c68d08 { char p[16]; u32 fl; };
extern "C" int sprintf_00c68d08(char* s, const char* f, ...) __asm__("fn_00bc8890");
Ot_00c68d08 ip_00c68d08(const void* t, Ot_00c68d08 d, Io_00c68d08& io, char fill, char* s, u32 n) __asm__("fn_00c682a0");
extern "C" Ot_00c68d08 fn_00c68d08(const void* t, Ot_00c68d08 d, Io_00c68d08& io, char fill, unsigned long long v) {
  char ac[64]; int n; u32 fl = io.fl;
  if ((fl & 0xe00) == 0x400) { if (fl & 8) n = sprintf_00c68d08(ac, "%#llo", v); else n = sprintf_00c68d08(ac, "%llo", v); }
  else if ((fl & 0xe00) == 0x800) {
    if (fl & 4) { if (fl & 8) n = sprintf_00c68d08(ac, "%#llX", v); else n = sprintf_00c68d08(ac, "%llX", v); }
    else { if (fl & 8) n = sprintf_00c68d08(ac, "%#llx", v); else n = sprintf_00c68d08(ac, "%llx", v); } }
  else { n = sprintf_00c68d08(ac, "%llu", v); }
  return ip_00c68d08(t, d, io, fill, ac, n);
}
// as .fn_00c68d08 00c68d08
