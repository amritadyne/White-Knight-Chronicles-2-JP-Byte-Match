#include "wkc2.h"
struct SV { int t, v; }; struct T; struct G { char z[112]; T* t; }; extern "C" { extern G* g_014fae3c; extern struct Hx g_011aff30; u32 fn_0003f9e4(SV*); const char* fn_0003faac(SV*); u32 fn_000769b4(struct Hx*, const char*, int, int, int, int); void fn_002138c8(T*, u32, int); void fn_0014433c(u32, int); }
struct H { int z; u32 h; SV a[1]; }; extern "C" { static u8 __attribute__((noinline)) stub_00337188(u32 a0, SV* a1, int a2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }

inline u32 key(SV* v) { return v->t == 2 ? fn_000769b4(&g_011aff30, fn_0003faac(v), 0, -1, 0, 0) : fn_0003f9e4(v); }
extern "C" int fn_00356e64(SV* v, int n) { if (!stub_00337188(((H*)((char*)v - 8))->h, v, n)) { u32 k = key(v); int y = 1; if (n > 1) y = fn_0003f9e4(v + 1); fn_002138c8(g_014fae3c->t, k, 0); if (y) fn_0014433c(k, 0); } return 1; }
