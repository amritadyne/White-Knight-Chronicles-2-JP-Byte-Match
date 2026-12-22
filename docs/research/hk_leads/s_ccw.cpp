// for: 1031774
// flags: -O2
#include "wkc2.h"
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
//BODY
typedef u16 E;
extern "C" int coll_@A(const E* a, const E* b, u32 h) __asm__("fn_00bbfbe8");
struct Co_@A { char p[12]; u32 h; };
@{#define TAIL { u32 k = n1 - n2; return k == 0 ? 0 : n1 < n2 ? -1 : 1; }
@|#define TAIL { u32 k = n1 - n2; if (k == 0) return 0; return n1 < n2 ? -1 : 1; }
@}static inline int cr(const u32& a, const u32& b) { return a == b ? 0 : a < b ? -1 : 1; }
static inline int cr2(const u32& a, const u32& b) { return a < b ? -1 : a == b ? 0 : 1; }
static inline int cv(u32 a, u32 b) { return a == b ? 0 : a < b ? -1 : 1; }
static inline int cw(u32 a, u32 b) { if (a == b) return 0; if (a < b) return -1; return 1; }
static inline int lcoll(const E* f1, const E* l1, const E* f2, const E* l2, const u32& h) {
  @{Bs<E> s1, s2; u32 n2 = l2 - f2; u32 n1 = l1 - f1;@|Bs<E> s1, s2; u32 n1 = l1 - f1; u32 n2 = l2 - f2;@|Bs<E> s1; u32 n1 = l1 - f1; Bs<E> s2; u32 n2 = l2 - f2;@|Bs<E> s1; u32 n2 = l2 - f2; Bs<E> s2; u32 n1 = l1 - f1;@|u32 n2 = l2 - f2; Bs<E> s1, s2; u32 n1 = l1 - f1;@}
  if (0 < n1 && l1[-1] != 0) { s1.assign(f1, l1); f1 = s1.cstr(); }
  if (0 < n2 && l2[-1] != 0) { s2.assign(f2, l2); f2 = s2.cstr(); }
  @{int a; u32 n;@|u32 n; int a;@} for (; 0 < n1 && 0 < n2; ) {
    a = coll_@A(f1, f2, h); if (a != 0) return a;
    n = Tr<E>::len(f1) + 1;
    @{if (n1 <= n || n2 <= n)@|if (n >= n1 || n >= n2)@|if (n1 <= n || n >= n2)@} return n1 < n2 ? -1 : n1 != n2;
    @{f1 += n; f2 += n; n1 -= n; n2 -= n;@|n1 -= n; n2 -= n; f1 += n; f2 += n;@|n1 -= n; f1 += n; n2 -= n; f2 += n;@|f2 += n; f1 += n; n2 -= n; n1 -= n;@|n2 -= n; n1 -= n; f2 += n; f1 += n;@} }
  TAIL
}
int fn_@A(const Co_@A* t, const E* f1, const E* l1, const E* f2, const E* l2) { return lcoll(f1, l1, f2, l2, t->h); }
