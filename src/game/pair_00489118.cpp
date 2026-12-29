#include "wkc2.h"
struct Sv { u32 t, v; };
extern "C" int fn_00041b4c(Sv*);
extern "C" float fn_00041b94(Sv*);
extern "C" const char* fn_00041bd0(Sv*);
struct A; struct E48 { const char* k0; int k4; float f[10]; }; struct W { char p[8]; bool b8; }; struct G { char p[180]; W* k180; }; extern G g_014faca0;
extern "C" static A* __attribute__((noinline)) stub_00487988(W* p0) { A* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static E48* __attribute__((noinline)) stub_00487910(W* p0) { E48* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_004879c8(W* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_00487454(W* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_00487a08(W* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" bool fn_00489118(Sv* a) { W* w = g_014faca0.k180; if (w->b8) return false; A* x = stub_00487988(w); E48* b = stub_00487910(g_014faca0.k180); E48* e = b + stub_004879c8(g_014faca0.k180); if (!stub_00487454(g_014faca0.k180) || !e || !x) return false;
const char* s = fn_00041bd0(a++); int n = fn_00041b4c(a++); float f0 = fn_00041b94(a++); float f1 = fn_00041b94(a++); float f2 = fn_00041b94(a++); float f3 = fn_00041b94(a++); float f4 = fn_00041b94(a++); float f5 = fn_00041b94(a++); float f6 = fn_00041b94(a++); float f7 = fn_00041b94(a++); float f8 = fn_00041b94(a++); float f9 = fn_00041b94(a);
e->k0 = s; e->k4 = n; e->f[0] = f0; e->f[1] = f1; e->f[2] = f2; e->f[3] = f3; e->f[4] = f4; e->f[5] = f5; e->f[6] = f6; e->f[7] = f7; e->f[8] = f8; e->f[9] = f9; stub_00487a08(g_014faca0.k180); return true; }
