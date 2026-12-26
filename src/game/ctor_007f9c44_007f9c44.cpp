#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
extern "C" void __attribute__((noinline)) stub_007f9afc(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_007f79a4(void* p) { __asm__(""); }
struct Root { virtual ~Root() {} virtual void k(); };
struct Tab { u32 m[16]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; m[8] = 0; m[9] = 0; m[10] = 0; m[11] = 0; m[12] = 0; m[13] = 0; m[14] = 0; m[15] = 0; } };
struct M_007f9c44 { int a[70]; M_007f9c44() { stub_007f9afc(this); } ~M_007f9c44() { stub_007f79a4(this); } };
struct D_007f9c44 : Root { char p[32]; u32 f36; char o[76]; char q[4]; Tab t; M_007f9c44 m; u32 f464, f468; u32 f472; char r[12]; bool f488; D_007f9c44(); virtual void k(); };
D_007f9c44::D_007f9c44() { t.clear(); f36 = 0; fn_00046278(o);
f488=0;
f464=0;
f468=0;
f472=0;
}
