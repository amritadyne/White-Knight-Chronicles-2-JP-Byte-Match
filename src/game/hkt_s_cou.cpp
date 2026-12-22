#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Cw { u32 a; int b; };
extern "C" int m2w_01028998(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int cvt_01028998(char* s, u16 c, Mb* st, void* a, u32 b) __asm__("fn_00b97bdc");
static inline int wc(char* s, u16 c, Mb* st, const Cw* p) { return cvt_01028998(s, c, st, (void*)p->a, p->b); }
struct Cc_01028998 { void* v; u32 r; Cw cv; };
extern "C" int fn_01028998(const Cc_01028998* t, Mb& st, const u16* f1, const u16* l1, const u16*& m1, char* f2, char* l2, char*& m2) {
  m1 = f1; m2 = f2; int ans = m1 == l1 ? 0 : 1; int n; char buf[8]; Mb sv;
  while (m1 != l1 && m2 != l2)
    if (2 < l2 - m2) { if ((n = wc(m2, *m1, &st, &t->cv)) < 0) return 2; else { ++m1; m2 += n; ans = 0; } }
    else { sv = st; if ((n = wc(buf, *m1, &st, &t->cv)) < 0) return 2; else if (l2 - m2 < n) { st = sv; return ans; } else { fn_00b90ec8(m2, buf, n); ++m1; m2 += n; ans = 0; } }
  return ans; }
