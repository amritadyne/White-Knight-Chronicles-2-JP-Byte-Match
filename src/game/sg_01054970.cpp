#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
extern "C" int spf_01054970(char* b, const char* f, ...) throw() __asm__("fn_00b98e08");
struct Oi_01054970 { bool f; void* b; };
struct Mp_01054970 { void* v; u32 r; 
  Oi_01054970 putm(Oi_01054970 d, bool i, void* io, E fill, bool neg, Bs<E> s) const __asm__("fn_0104f854");
  Oi_01054970 do_put(Oi_01054970 d, bool i, void* io, E fill, double v) const; };
Oi_01054970 Mp_01054970::do_put(Oi_01054970 d, bool i, void* io, E fill, double v) const {
  bool neg = false; if (v < 0) neg = true, v = -v; u32 x; for (x = 0; 1e35 <= v && x < 5000; x += 10) v /= 1e10; Bs<E> s; char b[40]; int n = spf_01054970(b, "%.0Lf", v); for (int k = 0; k < n; ++k) s.appendi(1, b[k]); s.appendi(x, '0'); return putm(d, i, io, fill, neg, s);
}
// as ._ZNK11Mp_010549706do_putE11Oi_01054970bPvcd 01054970
