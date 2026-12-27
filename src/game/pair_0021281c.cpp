#include "wkc2.h"
struct S { char p[62]; struct M { u8 c[4]; } m[30]; u32* t; }; extern u32 g_0021281c_0[];
extern "C" u32 fn_0021281c(S* s, int k, u8 a, u8 b) { u32 r = 0; if (s->t) { r = s->t[s->m[k * 6 + a].c[b]]; if (r) return r; } if (!b) r = g_0021281c_0[k]; return r; }
