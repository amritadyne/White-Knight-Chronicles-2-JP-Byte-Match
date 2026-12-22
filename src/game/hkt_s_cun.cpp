#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Cw { u32 a; int b; };
extern "C" int m2w_01028860(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int cvt_01028860(char* s, u16 c, Mb* st, void* a, u32 b) __asm__("fn_00b97bdc");
static inline int wc(char* s, u16 c, Mb* st, const Cw* p) { return cvt_01028860(s, c, st, (void*)p->a, p->b); }
struct Cc_01028860 { void* v; u32 r; Cw cv; };
extern "C" int fn_01028860(const Cc_01028860* t, Mb& st, char* f2, char* l2, char*& m2) {
  m2 = f2; int ans = 0; int n; char buf[8]; Mb sv; sv = st;
  if ((n = wc(buf, 0, &st, &t->cv)) <= 0) ans = 2;
  else if (l2 - m2 < --n) { st = sv; ans = 1; }
  else if (0 < n) { fn_00b90ec8(m2, buf, n); m2 += n; }
  return ans; }
