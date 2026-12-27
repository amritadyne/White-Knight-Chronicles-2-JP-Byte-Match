#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void* fn_00bc2f30(void*, int, u32);void __attribute__((noinline)) stub_005c3e58(void* a) { g_any++; }
void __attribute__((noinline)) stub_005c4bfc(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { char c[20]; void r() { stub_005c3e58(this); } }; struct Q { E e[64]; u32 x, y, n; void clr() { for (E* p = e; p != e + 64; p++) p->r(); fn_00bc2f30(this, -1, 1292); n = 0; } }; struct A { Q q[2]; };
extern "C" void fn_005c508c(A* a) { a->q[0].clr(); a->q[1].clr(); stub_005c4bfc(a); }
