#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void fn_0050a8c0(void*, float);bool __attribute__((noinline)) stub_005088c8(void* a) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct A { char p[288]; char m[992]; u64 a : 33, b : 1, c : 30; char q[192]; u64 d : 32, e : 1, f : 31; u8 B() const { return b; } u8 E() const { return e; } }; struct P { int a, b, c; float f; };
extern "C" void fn_005092e0(A* a, P* p) { __typeof__(p->f) x_0 = p->f; if (a->E() && stub_005088c8(a) && a->B()) fn_0050a8c0(a->m, x_0);}
