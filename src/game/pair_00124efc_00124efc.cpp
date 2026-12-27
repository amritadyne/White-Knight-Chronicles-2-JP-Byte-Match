#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct A;void __attribute__((noinline)) stub_00124db8(void* a) { g_any++; }
void __attribute__((noinline)) stub_00124c74(void* a, int b) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { char p[17244]; s8 r; char z; s16 i; }; struct T { int k; s8 (A::*f)(); }; extern "C" T g_01420c2c[];
extern "C" s8 fn_00124efc(A* a) { int r = (a->*g_01420c2c[a->i].f)(); if (r) { switch (r) { case -2: stub_00124db8(a); stub_00124c74(a, 1); break; } } return a->r; }
