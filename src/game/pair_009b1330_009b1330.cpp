#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void* fn_00bc80a0(void*, int, u32);void __attribute__((noinline)) stub_009b00a4(void* a) { g_any++; }
void __attribute__((noinline)) stub_009b004c(void* a) { g_any++; }
void __attribute__((noinline)) stub_009b10ec(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct L1 { struct E { char p[60]; E() { stub_009b00a4(this); } } e[16]; int a[2]; int n; void clr() { fn_00bc80a0(this, -1, 972); n = 0; } L1() { clr(); } };
struct L2 { struct E { char p[48]; E() { stub_009b004c(this); } } e[16]; int a[2]; int n; void clr() { fn_00bc80a0(this, -1, 780); n = 0; } L2() { clr(); } };
struct D_009b1330 { L1 a; L2 b; D_009b1330(); };
D_009b1330::D_009b1330() { stub_009b10ec(this); }
