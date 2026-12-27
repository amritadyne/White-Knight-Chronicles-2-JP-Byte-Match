#include "wkc2.h"
struct E { u32 v; char p[28]; }; extern u32 g_0032f368_1[]; extern E g_0032f368_0[]; struct S { char p[116]; u8 k; };
extern "C" E* fn_0032f368(S* s, u32 i) { if (i > 9) return 0; if (i == 9) g_0032f368_0[9].v = g_0032f368_1[s->k]; return &g_0032f368_0[i]; }
