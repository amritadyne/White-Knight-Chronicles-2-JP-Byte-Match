#include "wkc2.h"
struct SV { int t, v; }; struct R { char z[16]; u32 a; char y[16]; s16 b; }; struct G { int st; }; extern G* g_014fab20;
extern "C" { static R* __attribute__((noinline)) stub_0045e890(G* a0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { u32 fn_00041b4c(SV*);
extern "C" int fn_004621e0(SV* v, int n) { R* r = stub_0045e890(g_014fab20); if (!r) return 0; r->a = fn_00041b4c(v++); s16 k = 0; if (n > 1) k = fn_00041b4c(v); if (g_014fab20->st == 9) r->b = k; return 1; } }
