#include "wkc2.h"
#include "wkc2_xstring.h"
extern int cx_v0;
extern int cx_v1;
extern int cx_v2;
extern int cx_v3;
extern int cx_v4;
extern int cx_v5;
extern int cx_v6;
extern int cx_v7;
extern int cx_v8;
extern int cx_v9;
extern int cx_v10;
extern int cx_v11;
extern int cx_v12;
extern int cx_v13;
extern int cx_v14;
extern int cx_v15;
extern int cx_v16;
extern int cx_v17;
extern int cx_v18;
extern int cx_v19;
extern int cx_v20;
struct Mb { void* a; u16 b, c; }; struct Cw { u32 a; int b; };
extern "C" int m2w_0102822c(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int cvt_0102822c(char* s, u16 c, Mb* st, void* a, u32 b) __asm__("fn_00b97bdc");
static inline int wc(char* s, u16 c, Mb* st, const Cw* p) { return cvt_0102822c(s, c, st, (void*)p->a, p->b); }
struct Cc_0102822c { void* v; u32 r; Cw cv; };
extern "C" int fn_0102822c(const Cc_0102822c* t, Mb& st, const char* f1, const char* l1, const char*& m1, u16* f2, u16* l2, u16*& m2) {
  m1 = f1; m2 = f2; int ans = m1 == l1 ? 0 : 1;
  while (m1 != l1 && m2 != l2) { int n;  switch (n = m2w_0102822c(m2, m1, l1 - m1, &st, (void*)t->cv.a)) {
    case -2: m1 = l1; return ans; case -1: return 2;
    case 0: if (*m2 == 0) n = fn_00b93984(m1) + 1;
    default: m1 += n; ++m2; ans = 0; } }
  return ans; }
