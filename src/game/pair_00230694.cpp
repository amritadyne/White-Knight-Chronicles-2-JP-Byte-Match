#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; struct T { T() {} char z[94]; s16 o; }; struct TT { T* t; }; struct GG { char z[32]; int n; signed char z1[8]; TT* t; }; extern "C" { extern GG* g_014dcad8; u32 fn_00041b4c(SV*); }
extern "C" int fn_00230694(SV* v, int n) { GG* g = g_014dcad8; T* t = g->t->t; u16 x_0 = t->o; __typeof__(g->n) x_1 = g->n; int k = x_1; for (int i = 0; n > i; i++) ((u32*)((char*)t + x_0))[k + i] = fn_00041b4c(v++); u32 x_2 = g->n; g->n = n + x_2; return 0;}
