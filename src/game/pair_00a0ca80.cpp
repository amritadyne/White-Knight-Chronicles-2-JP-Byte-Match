#include "wkc2.h"
struct P { u32 z[3]; int k; }; struct X { char p[1024]; P* p2; }; struct M { u32 a, b; }; struct G { char p[304]; X* x; u32 z; void (*cb)(M*); u32 u; }; struct H { char p[288]; int f; }; extern "C" { extern G g_00a0ca80_0; extern H* g_00a0ca80_1; u32 fn_00a13968(X*, int); }
extern "C" {
extern "C" u32 fn_00a0ca80() { X* x = g_00a0ca80_0.x; if (!x) return 0; if (g_00a0ca80_1->f) return 0; P* p = x->p2; if (!p) return 10; if (p->k != 4 && p->k != 5) return 0; u32 r = fn_00a13968(x, -1); if (r) return r; g_00a0ca80_1->f = 1; if (g_00a0ca80_0.cb) { M m; m.a = r; m.b = g_00a0ca80_0.u; g_00a0ca80_0.cb(&m); g_00a0ca80_0.cb = 0; g_00a0ca80_0.u = 0; } return r; }
}
