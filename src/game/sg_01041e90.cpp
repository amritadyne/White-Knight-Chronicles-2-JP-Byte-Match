#include "wkc2.h"
typedef u16 E;
extern "C" int spf_01041e90(char* b, const char* f, ...) __asm__("fn_00b98e08");
struct Oi_01041e90 { bool f; void* b; };
struct Io_01041e90 { u32 v[4]; int fl; int pr; };
static inline int fmt_01041e90(char* b, int fl, int s, double v) { int ff = fl & 0x3000; if (ff == 0x2000) { if (fl & 0x20) { if (fl & 0x10) return spf_01041e90(b, "%+#.*Lf", s, v); else return spf_01041e90(b, "%+.*Lf", s, v); }
  else { if (fl & 0x10) return spf_01041e90(b, "%#.*Lf", s, v); else return spf_01041e90(b, "%.*Lf", s, v); } }
  else if (ff == 0x1000) { if (fl & 0x20) { if (fl & 0x10) return spf_01041e90(b, "%+#.*Le", s, v); else return spf_01041e90(b, "%+.*Le", s, v); }
  else { if (fl & 0x10) return spf_01041e90(b, "%#.*Le", s, v); else return spf_01041e90(b, "%.*Le", s, v); } }
  else { if (fl & 0x20) { if (fl & 0x10) return spf_01041e90(b, "%+#.*Lg", s, v); else return spf_01041e90(b, "%+.*Lg", s, v); }
  else { if (fl & 0x10) return spf_01041e90(b, "%#.*Lg", s, v); else return spf_01041e90(b, "%.*Lg", s, v); } } }
struct Np_01041e90 { void* v; u32 r;
  Oi_01041e90 fput(Oi_01041e90 d, Io_01041e90& io, E fill, const char* b, u32 bp, u32 ap, u32 tz, u32 n) const __asm__("fn_01040308");
  Oi_01041e90 do_put(Oi_01041e90 d, Io_01041e90& io, E fill, double v) const; };
Oi_01041e90 Np_01041e90::do_put(Oi_01041e90 d, Io_01041e90& io, E fill, double v) const {
  char b[108]; int pr = io.pr <= 0 && !(io.fl & 0x2000) ? 6 : io.pr; int sg = 36 < pr ? 36 : pr; pr -= sg; u32 bp = 0; u32 ap = 0;
  if ((io.fl & 0x3000) == 0x2000) { bool ng = v < 0; if (ng) v = -v;
    for (; 1e35 <= v && bp < 5000; bp += 10) v /= 1e10; if (0 < v) for (; 10 <= pr && v <= 1e-35 && ap < 5000; ap += 10) { v *= 1e10; pr -= 10; } if (ng) v = -v; } int n = fmt_01041e90(b, io.fl, sg, v);
  return fput(d, io, fill, b, bp, ap, pr, n);
}
// as ._ZNK11Np_01041e906do_putE11Oi_01041e90R11Io_01041e90td 01041e90
