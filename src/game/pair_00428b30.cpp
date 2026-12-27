#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; struct R { char p[8]; u8 b[8]; char q[8]; }; struct M { char p[2884]; R* l; u16 z, cur; }; extern "C" { extern M* g_014faa20; u32 fn_00041b4c(SV*); }
extern "C" int fn_00428b30(SV* v, int n) { M* m = g_014faa20; R* r = (R*)((u32)m->cur * sizeof(R) + (u32)m->l); for (int i = 0; i < n; i++) r->b[i] = fn_00041b4c(v++); if (n == 8) { r->b[7] = r->b[6]; r->b[6] = r->b[5]; r->b[5] = r->b[4]; r->b[4] = 0; } return 1; }
