#include "wkc2.h"
struct C2 { u32 a, b; }; struct I { u32 a[12]; u16 b[12]; }; struct K { u32 z[2]; I i[6]; }; struct X { K* k; u16 y; u16 j; char p[10]; u16 n; }; struct G { u32 z; X* x; }; extern "C" { extern G g_008c51e0_0; u32 fn_00bc9020(C2*); }
extern "C" {
extern "C" int fn_008c51e0(C2* s) { X* x = g_008c51e0_0.x; if (!x->k) return 0; I* p = &x->k[x->j].i[x->n]; for (int i = 0; i < 12; i++) { p->a[i] = fn_00bc9020(s++); p->b[i] = fn_00bc9020(s++); } g_008c51e0_0.x->n++; return 1; }
}
