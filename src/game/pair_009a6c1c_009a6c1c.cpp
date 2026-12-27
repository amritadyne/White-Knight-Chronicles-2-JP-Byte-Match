#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" void* fn_00bc2f10(void*, const void*, u32);
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_009a61d4(void* a) { fn_00bc2f10(0, 0, 0); }
void __attribute__((noinline)) stub_009a5fb0(void* a) { fn_00bc2f10(0, 0, 0); }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { char p[72]; ~E() { stub_009a5fb0(this); } }; struct M1 { int a; ~M1() __asm__("fn_009aaa64"); }; struct M2 { char p[164]; ~M2() __asm__("fn_00bcd400"); }; struct Z { E e[256]; }; struct D_009a6c1c { Z e; char p[2224]; M1 a; M2 b; int c; int d; ~D_009a6c1c(); };
D_009a6c1c::~D_009a6c1c() { stub_009a61d4(this); c = 0; d = 0; }
