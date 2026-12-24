extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00bcdf90(void*, int, int, int);
static inline void CK(bool b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct G_00b3f59c { u32 a, b, c, d; int x[4]; u32 l, n; }; struct R_00b3f59c { G_00b3f59c* g; int y; u32 b, c, e;  };
void f_00b3f59c(R_00b3f59c* r) { CK(r->c >= r->e); G_00b3f59c* g = r->g; u32 n = r->e - r->b; CK(g->l != 0 && g->n >= n); g->d += n; if (g->c == g->d) g->d = g->a; g->l = 0; g->n = 0; r->g = 0; r->y = 0; fn_00bcdf90(&r->b, 0, 0, 0); }
// as ._Z10f_00b3f59cP10R_00b3f59c 00b3f59c
