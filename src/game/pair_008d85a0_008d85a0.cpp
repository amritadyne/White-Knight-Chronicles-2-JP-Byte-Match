#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct H { u32 a, b, c; }; H fn_00bc8a30(u32); void* fn_00bc9490(H, u32, int);bool __attribute__((noinline)) stub_008d822c(void* a, int b) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { void* p; void* q; u32 a, b; char z[2492]; u32 c; };
extern "C" bool fn_008d85a0(A* a) { 
a->c = 0;
a->b = 0x20000;
a->q = fn_00bc9490(fn_00bc8a30(28), a->b, 0); a->a = 167040; a->p = fn_00bc9490(fn_00bc8a30(28), a->a, 0); return stub_008d822c(a, 0); }
