#include "wkc2.h"
#define XS_AI __attribute__((always_inline))
#define XS_MY2
#define XS_CPYT
#define XS_CCI
#define XS_QN
#define XS_DTD
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
extern "C" int spf_01055770(char* b, const char* f, ...) throw() __asm__("fn_00b98e08");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01055770(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_01055770(&w, &c, 1, &s, cv); return w; }
/* dead code: only its size counts, against the limit on inlining into one function */
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P8_ P8_ P8_ }
struct Oi_01055770 { bool f; void* b; };
struct Mp_01055770 { void* v; u32 r; void* cv;
  Oi_01055770 putm(Oi_01055770 d, bool i, void* io, E fill, bool neg, Bs<E> s) const __asm__("fn_0104f854");
  Oi_01055770 do_put(Oi_01055770 d, bool i, void* io, E fill, const Bs<E>& v) const; };
Oi_01055770 Mp_01055770::do_put(Oi_01055770 d, bool i, void* io, E fill, const Bs<E>& v) const {
  pad_((u32)io);
  bool neg; const E* p = v.my(); if (*p != '-') neg = false; else neg = true, ++p; u32 n; const E* q = p; for (n = 0; '0' <= *q && p[n] <= '9'; ++q) ++n; Bs<E> s(p, n); if (n == 0) s.appendi(1, '0'); return putm(d, i, io, fill, neg, s);
}
// as ._ZNK11Mp_010557706do_putE11Oi_01055770bPvcRK2BsIcE 01055770
