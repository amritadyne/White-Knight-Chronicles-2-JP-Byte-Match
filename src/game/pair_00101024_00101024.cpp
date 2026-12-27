#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void fn_00144930(int, int); void fn_001448d8(int);void __attribute__((noinline)) stub_000f9eec(void* a, int b) { g_any++; }
void __attribute__((noinline)) stub_00100db4(void* a, int b) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { char p[774392]; s64 id : 32; u64 x : 8; u64 b : 1; u64 c1 : 1; u64 y : 22; u8 c() const { return c1; } };
extern "C" void fn_00101024(A* a, int on) { if (on) { a->b = 1; if (a->c()) { stub_000f9eec(a, 6); stub_00100db4(a, a->id); } fn_00144930(a->id, 1); } else { stub_000f9eec(a, 7); fn_001448d8(a->id); } }
