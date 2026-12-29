#include "wkc2.h"
struct S; struct ST { char p[528]; }; struct E { char p[36]; char* n; char* q; u8 b; u32 zz; }; extern u32 g_01429064;
extern "C" ST* fn_0003dd04(ST*);
extern "C" void fn_0003f364(ST*, const char*, const void*);
extern "C" u8 fn_0003dda0(ST*, int);
extern "C" static u8 __attribute__((noinline)) stub_00320a64(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_00320f20(S* s, E* e, int n, int f) { if (!e || !n) return; ST t; fn_0003dd04(&t); bool all = f && stub_00320a64(s); for (int i = 0; i != n; i++, e++) { if (all) { e->b = 1; continue; } if (e->n) { fn_0003f364(&t, e->n, &g_01429064); if (!fn_0003dda0(&t, 0)) { e->b = 1; continue; } } e->b = 0; } }
