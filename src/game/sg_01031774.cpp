#include "wkc2.h"
#define XS_TIDY_CALL
#define XS_MY2
#define XS_LENT
#define XS_WMT
#include "wkc2_xstring.h"

typedef u16 E;
extern "C" int coll_01031774(const E* a, const E* b, u32 h) __asm__("fn_00bbfbe8");
struct Co_01031774 { char p[12]; u32 h; };
#define TAIL { u32 k = n1 - n2; return k == 0 ? 0 : n1 < n2 ? -1 : 1; }
static inline int cz(u32 a, u32 b) { return a > b ? -1 : 1; }
static inline int cr(const u32& a, const u32& b) { return a == b ? 0 : a < b ? -1 : 1; }
static inline int cr2(const u32& a, const u32& b) { return a < b ? -1 : a == b ? 0 : 1; }
static inline int cv(u32 a, u32 b) { return a == b ? 0 : a < b ? -1 : 1; }
static inline int cw(u32 a, u32 b) { if (a == b) return 0; if (a < b) return -1; return 1; }
static inline int lcoll(const E* f1, const E* l1, const E* f2, const E* l2, const u32& h) {
  Bs<E> s1, s2; const E* const& e2 = l2; u32 n2 = e2 - f2; u32 n1 = l1 - f1;
  if (0 < n1 && l1[-1] != 0) { s1.assign(f1, l1); f1 = s1.cstr(); }
  if (0 < n2 && l2[-1] != 0) { s2.assign(f2, l2); f2 = s2.cstr(); }
  int a; u32 n; for (; 0 < n1 && 0 < n2; ) {
    a = coll_01031774(f1, f2, h); if (a != 0) return a;
    n = Tr<E>::len(f1) + 1;
    if (n1 <= n || n2 <= n) return n1 < n2 ? -1 : n1 != n2;
    f1 += n; f2 += n; n1 -= n; n2 -= n; }
  TAIL
}
int fn_01031774(const Co_01031774* t, const E* f1, const E* l1, const E* f2, const E* l2) { return lcoll(f1, l1, f2, l2, t->h); }
// as ._Z11fn_01031774PK11Co_01031774PKtS3_S3_S3_ 01031774
