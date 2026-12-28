#include "wkc2.h"
struct R { u32 a, b, c, d, k, e, f; u16 h, i; u32 n; u32 z; u8 y; R(u32 k_) : a(0), b(0), c(0), d(0), k(k_), e(0), f(0), h(0), i(0), n(24), z(0), y(0) {} }; struct W { char p[20]; void* o; }; extern "C" { extern W* g_014fae3c; } extern "C" int fn_0098afc8(void*, R);
extern "C" { extern int g_011aff30; struct C2 { u32 a, b; }; int fn_00bcd280(C2*); const char* fn_00bcd2a0(C2*); u32 fn_00bc86f0(int*, const char*, int, int, int, int);
int fn_009969fc(C2* a) { void* o = g_014fae3c->o; u32 k = 0; if (a->a == 2) k = fn_00bc86f0(&g_011aff30, fn_00bcd2a0(a), 0, -1, 0, 0); else if (a->a == 0) k = fn_00bcd280(a); R r(k); fn_0098afc8(o, r); return 1; } }
