#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct A;void __attribute__((noinline)) stub_00124db8(void* a) { g_any++; }
void __attribute__((noinline)) stub_00124c74(void* a, int b) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { char p[16360]; s8 r; char z; s16 i; }; struct T { int k; s8 (A::*f)(); }; extern "C" T g_01420b90[];
extern "C" int fn_001251e0(A* a) { if (!(a->*g_01420b90[a->i].f)()) { stub_00124db8(a); stub_00124c74(a, 1); } return a->r; }
