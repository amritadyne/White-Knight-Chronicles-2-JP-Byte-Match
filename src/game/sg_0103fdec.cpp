#include "wkc2.h"
#define XS_AI __attribute__((always_inline))
#define XS_AIE __attribute__((always_inline))
#define XS_MY2
#define XS_CPYT
#define XS_CCI
#define XS_QN
#define XS_DTK
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
extern "C" int spf_0103fdec(char* b, const char* f, ...) throw() __asm__("fn_00b98e08");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_0103fdec(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_0103fdec(&w, &c, 1, &s, cv); return w; }
/* dead code: only its size counts, against the limit on inlining into one function */
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P8_ }
struct Oi_0103fdec { bool f; void* b; };
struct Mp_0103fdec { void* v; u32 r; void* cv;
  Oi_0103fdec putm(Oi_0103fdec d, bool i, void* io, E fill, bool neg, Bs<E> s) const __asm__("fn_01037b64");
  Oi_0103fdec do_put(Oi_0103fdec d, bool i, void* io, E fill, const Bs<E>& v) const; };
Oi_0103fdec Mp_0103fdec::do_put(Oi_0103fdec d, bool i, void* io, E fill, const Bs<E>& v) const {
  pad_((u32)io);
  const E& Z = mk('0', cv);
  bool neg = false;
  const E* p = v.my(); if (*p == mk('-', cv)) neg = true, ++p; u32 n;
  /* dead too: shifts the value numbering and with it the operand order of the first comparison */
  { int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; } 
  for (n = 0; Z <= p[n] && p[n] <= Z + 9; ++n) ;
  Bs<E> s(p, n);
  if (n == 0) s.appendi(1, Z);
  return putm(d, i, io, fill, neg, s);
}
// as ._ZNK11Mp_0103fdec6do_putE11Oi_0103fdecbPvtRK2BsItE 0103fdec
