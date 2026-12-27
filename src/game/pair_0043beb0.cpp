#include "wkc2.h"
struct SV { int t, v; }; struct T { char z[24]; u32 z1 : 16; u32 b : 1; u32 z2 : 15; void* p; char z3[24]; }; struct G { int z; T* t; int z1; int n; }; extern "C" { extern G* g_014faa78; char* fn_00041bd0(SV*); void* fn_0003f3ec(char*, char*); int fn_00041b4c(SV*); }
static inline void setb(T* t, bool b) { t->b = b; }
extern "C" int fn_0043beb0(SV* a, int n) { G* g = g_014faa78; T* t = &g->t[g->n]; char* s = fn_00041bd0(a); t->p = fn_0003f3ec(s, s); bool b = false; if (n > 1 && fn_00041b4c(a + 1)) b = true; t->b = b; return 1; }
