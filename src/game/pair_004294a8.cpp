#include "wkc2.h"
struct C2 { u32 a, b; }; struct E { char p[10]; u16 a, b; char q[6]; u32 z : 16; u32 k : 4; u32 y : 12; u32 w; }; struct G { char p[2900]; E* e; u16 y; u16 n; }; extern "C" { extern G* g_004294a8_0; float fn_00041b94(C2*); int fn_00041b4c(C2*); }
extern "C" {
extern "C" int fn_004294a8(C2* s, int n) { float a = fn_00041b94(s++); float b = fn_00041b94(s++); E* e = &g_004294a8_0->e[g_004294a8_0->n]; u16 x = 10000; u16 y = 10000; if (a != 0.0f) x = (u16)a; if (b != 0.0f) y = (u16)b; e->a = x; e->b = y; if (n > 2) e->k = fn_00041b4c(s); return 1; }
}
