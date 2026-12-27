#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; struct R { u16 z : 4, n : 2, q : 2; u8 b[11]; }; struct GG { char z[2892]; R* l; char z1[2]; u16 cur; }; extern "C" { extern GG* g_014faa20; int fn_00041b4c(SV*); }
extern "C" int fn_004288e8(SV* v, int n) { R* r = &g_014faa20->l[g_014faa20->cur]; r->n = n; for (int i = 0; i < n; i++) r->b[i] = fn_00041b4c(v++); return 1; }
