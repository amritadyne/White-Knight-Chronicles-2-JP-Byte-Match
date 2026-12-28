#include "wkc2.h"
struct C2 { u32 a, b; }; struct E { char p[23]; u8 b[21]; }; struct W { char p[1316]; u32 i; E* e; }; struct GG { W* o; char z[2]; u8 f; }; extern "C" { extern GG g_0044bfb8_0; int fn_00041b4c(C2*); }
extern "C" {
extern "C" int fn_0044bfb8(C2* a, int n) { W* w = g_0044bfb8_0.o; E* e = &w->e[w->i]; for (int i = 0; i < n; i++) { e->b[i] = fn_00041b4c(a++); if (g_0044bfb8_0.f && i == 5) e->b[5] = 100; } return 1; }
}
