// for: 102f4b8
// flags: -O2
#include "wkc2.h"
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
//BODY
typedef u16 E;
extern "C" u32 xfrm_@A(E* a, const E* b, u32 n, u32 h) __asm__("fn_00bbfda4");
struct Co_@A { char p[12]; u32 h; };
static inline u32 lxfrm(E* f1, E* l1, const E* f2, const E* l2, const u32& h) {
  @{Bs<E> s; u32 c = 0; u32 n1 = l1 - f1;@|u32 n1 = l1 - f1; u32 c = 0; Bs<E> s;@}
  @{u32 n; u32 m;@|@}
  if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }
  for (;;) {
    @{u32 n; u32 m;@|@} n = xfrm_@A(f1, f2, n1, h) + 1; c += n;
    if (n1 < n) @{return c@|break@};
    m = Tr<E>::len(f2) + 1;
    if (n1 <= m) @{return c@|break@};
    @{f1 += n; f2 += m; n1 -= n;@|n1 -= n; f1 += n; f2 += m;@}
  }
  @{return c;@|@}
}
Bs<E> fn_@A(const Co_@A* t, const E* f, const E* l) {
  @{u32 c; Bs<E> s;@|Bs<E> s; u32 c;@}
  for (c = l - f; 0 < c; ) {
    s.resize(c); @{c = lxfrm(s.my(), s.my() + s.size(), f, l, t->h);@|u32 k = lxfrm(s.my(), s.my() + s.size(), f, l, t->h); c = k;@}
    if (@{c <= s.size()@|s.size() >= c@}) break;
  }
  s.resize(c);
  return s;
}
