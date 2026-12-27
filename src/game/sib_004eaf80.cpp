#include "wkc2.h"
#include "wkc2_vmath.h"
struct Ms { int k; int a, b, c; }; struct G { char p[164]; Ms* r; Ms* w; Ms* b; Ms* e; }; extern G g_014fd470;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct V2 { int a, b; void clr() { __builtin_memset(this, 0, 8); } V2() { clr(); } }; struct Mk { int k; V2 v; int c;  };
inline void push(G* g, int k) { Mk m; Ms* n = g->w + 1; if (n == g->e) n = g->b; if (n == g->r) return; m.k = k; m.c = 0; *(Mk*)g->w = m; g->w = n; }
extern "C" int fn_004eaf80() { push(&g_014fd470, 2); return 1; }
