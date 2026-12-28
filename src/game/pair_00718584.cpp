#include "wkc2.h"
struct M;  struct S { char p[44]; M* m; char q[152]; int k; char r[43107]; u8 b0; char q9[2410]; u8 b1, b2; }; struct TT { u32 a, b, c, d, e, f, g, h, i; }; struct W { char p[861152]; int k; }; struct G { char p[128]; W* w; };
struct S9 { char p[43311]; };
extern "C" { extern TT g_01509b94; extern G* g_014a54b8; u8 fn_006bc7a0(M*); void fn_006bc2d0(M*, u32); }
extern "C" void fn_00718584(S* s) { if (fn_006bc7a0(s->m) && s->k != 1) { if (s->b0) { fn_006bc2d0(s->m, g_01509b94.a); } else if (s->b1) { fn_006bc2d0(s->m, g_01509b94.b); } else if (s->b2) { fn_006bc2d0(s->m, g_01509b94.c); } else { fn_006bc2d0(s->m, g_01509b94.d); } } else { if (s->b0) { fn_006bc2d0(s->m, g_01509b94.e); } else if (s->b1) { fn_006bc2d0(s->m, g_01509b94.f); } else if (s->b2) { fn_006bc2d0(s->m, g_01509b94.g); } else { fn_006bc2d0(s->m, g_01509b94.h); } } if (g_014a54b8->w->k) fn_006bc2d0(s->m, g_01509b94.i); }
