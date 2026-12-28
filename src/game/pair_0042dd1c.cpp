#include "wkc2.h"
struct C2 { u32 a, b; }; struct E { char p[14]; u16 a, b; char q[10]; }; struct G { char p[2900]; E* e; u16 y; u16 n; }; extern "C" { extern G* g_0042dd1c_0; float fn_00041b94(C2*); } inline u16 cv(float f) { if (f > 600.0f) return 60000; if (f < 0.0f) return 0; return (u16)(f * 100.0f); }
extern "C" {
extern "C" int fn_0042dd1c(C2* s, int n) { E* e = &g_0042dd1c_0->e[g_0042dd1c_0->n]; e->a = cv(fn_00041b94(s++)); if (n == 2) e->b = cv(fn_00041b94(s)); return 1; }
}
