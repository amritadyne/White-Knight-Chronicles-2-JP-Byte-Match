#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct A;void __attribute__((noinline)) stub_000107a4(A* a) { g_any++; }
void __attribute__((noinline)) stub_00011f34(void* a) { g_any++; }
void __attribute__((noinline)) stub_00011bc8(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { char p[93912]; int a; char q[20]; bool f; char r[3]; int b; char s[12]; bool busy() const { return f && b != a; } }; struct A { E e[2]; int i; E* cur() { return &e[i]; } };
extern "C" void fn_00012890(A* a) { bool w = a->cur()->busy(); stub_000107a4(a); bool n = a->cur()->busy(); if (w && !n) stub_00011bc8(a->cur()); else stub_00011f34(a->cur()); }
