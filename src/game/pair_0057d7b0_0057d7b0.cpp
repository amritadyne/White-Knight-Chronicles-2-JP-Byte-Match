#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void* fn_00bc2f30(void*, int, u32);void __attribute__((noinline)) stub_0057d658(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct R { char p[108]; int n; char q[12]; R() { n = 0; } }; struct B1 { R r[256]; char p[8]; int n; B1() { clr(); } void clr() { fn_00bc2f30(this, -1, sizeof(*this)); n = 0; } }; template<int N> struct Bk { char d[N]; int n; Bk() { clr(); } void clr() { fn_00bc2f30(this, -1, sizeof(*this)); n = 0; } }; struct D_0057d7b0 { char p[236]; B1 a; Bk<4104> b; u16 h; char q[9602]; int k; char r[68]; Bk<2728> c; Bk<2728> d; Bk<1288> e; D_0057d7b0(); };
D_0057d7b0::D_0057d7b0() : h(0), k(0) { stub_0057d658(this); }
