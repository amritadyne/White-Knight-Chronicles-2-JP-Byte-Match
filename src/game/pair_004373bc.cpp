#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; extern "C" { int fn_00041b4c(SV*); const char* fn_00041bd0(SV*); float fn_00041b94(SV*); }
struct T3 { const char *a, *b, *c; }; struct E { char z[24]; T3 t; char z1[68]; }; struct GG { char z[32]; E* l; int z1; int k; }; extern GG* g_014faa54;
extern "C" { static bool __attribute__((noinline)) stub_00436534(GG* p0, int p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_004373bc(SV* v, int n) { GG* g = g_014faa54; if (!stub_00436534(g, -1)) return 0; E* e = &g->l[g->k]; T3 t; __builtin_memset(&t, 0, 12); t.a = fn_00041bd0(v++); if (n > 1) t.b = fn_00041bd0(v++); if (n > 2) t.c = fn_00041bd0(v); e->t = t; return 1; }
