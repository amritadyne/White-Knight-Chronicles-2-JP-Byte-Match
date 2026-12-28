#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_CCI
#define XS_DTK
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
extern "C" int spf_01042770(char* b, const char* f, ...) throw() __asm__("fn_00b98e08");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01042770(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_01042770(&w, &c, 1, &s, cv); return w; }
/* dead code: only its size counts, against the limit on inlining into one function */
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P1_ P1_ }
struct Oi_01042770 { bool f; void* b; };
struct Mp_01042770 { void* v; u32 r; void* cv;
  Oi_01042770 putm(Oi_01042770 d, bool i, void* io, E fill, bool neg, Bs<E> s) const __asm__("fn_01037b64");
  Oi_01042770 do_put(Oi_01042770 d, bool i, void* io, E fill, double v) const; };
Oi_01042770 Mp_01042770::do_put(Oi_01042770 d, bool i, void* io, E fill, double v) const {
  pad_((u32)io);
  bool neg = false; if (v < 0) neg = true, v = -v;
  u32 x; for (x = 0; 1e35 <= v && x < 5000; x += 10) v /= 1e10;
  Bs<E> s; char b[40]; int n = spf_01042770(b, "%.0Lf", v);
  for (int k = 0; k < n; ++k) s.appendi(1, mk(b[k], cv));
  s.appendi(x, mk('0', cv));
  return putm(d, i, io, fill, neg, s);
}
// as ._ZNK11Mp_010427706do_putE11Oi_01042770bPvtd 01042770
