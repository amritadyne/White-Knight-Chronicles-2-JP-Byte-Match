#include "wkc2.h"
extern "C" struct M { char p[8]; }; struct E { char p[94]; u16 a[43]; char q[44]; } __attribute__((aligned(4))); struct G { char p[1348]; u32 k; E* e; }; extern "C" { int fn_00041b4c(const M*); extern G* g_0044ba84_0; } extern "C" { int fn_0044ba84(const M* m, u32 n_) { E* t = g_0044ba84_0->e; u32 k = g_0044ba84_0->k; E* e = &t[k]; if (n_ != 0) { u32 n = n_; u16* q = e->a; int i = 0; do { *q++ = fn_00041b4c(m++); i++; } while (i != n && i != 43); } return 1; } }

