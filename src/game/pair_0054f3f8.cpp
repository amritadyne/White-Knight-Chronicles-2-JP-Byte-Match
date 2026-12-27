#include "wkc2.h"
#include "wkc2.h"
struct M { int a; u16 t; u8 b, b1; char z[12]; u32 id; u32 v; int w; char z1[24]; }; struct R { int a, b; }; struct T { int z; u8 k; char z1[19]; u32 h; }; extern "C" { void fn_00572b14(u32, u8); void fn_00c0ab48(M*); void fn_00562b3c(R*, T*, M*, int); }
extern "C" T* __attribute__((noinline)) stub_0054bb50() { T* r; asm volatile("" : "=r"(r)); return r; }
extern "C" void fn_0054f3f8() { T* t = stub_0054bb50(); if (t) { fn_00572b14(t->h, t->k); R r; M m; fn_00c0ab48(&m); m.t = 21; fn_00562b3c(&r, t, &m, 1); } }
