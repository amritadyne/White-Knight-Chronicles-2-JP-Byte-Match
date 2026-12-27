#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct Q { char p[12]; bool b; }; struct T { char p[320]; Q* q; }; struct M { int a, b; T* t; }; struct G { char p[108]; M* m; }; struct H { void* m; }; extern H* g_0082912c_0; extern G* g_0082912c_1; extern "C" { void* fn_00bc8250(void*); u8 fn_00bc8420(void*); u8 fn_00bc8430(void*); u8 fn_00bc8440(void*); u16 fn_00bc8450(void*); } extern "C" int fn_0082912c() { void* m = g_0082912c_0->m; void* a = fn_00bc8250(m); if (!fn_00bc8420(m) && !fn_00bc8430(a)) return 0; Q* q = g_0082912c_1->m->t->q; if (!fn_00bc8440(q)) return 0; if (!q->b) return 0; return NO(fn_00bc8450(q) == 0); }
