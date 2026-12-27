#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void* fn_005a3a98(void*); int fn_005a2990(void*); void* fn_00562e6c(void*, int); int fn_005604ec(void*, u16, void*); u32 fn_0059fc7c(void*, u8, void*); struct Gb { int n; u32 e[192]; }; Gb g_01502c68;u16 __attribute__((noinline)) stub_00559934(void* a) { g_any++; return g_any; }
u8 __attribute__((noinline)) stub_005582d8(void* a) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { void* p; };
extern "C" u32 fn_0055a86c(A* a, void* k) { if (fn_005a2990(fn_005a3a98(a)) != 5) return 0; void* q = fn_00562e6c(a->p, 0); u32* e = g_01502c68.e; fn_00bc2f30(e, 0, 768); u32 n = fn_005604ec(q, stub_00559934(a), e); if (!n) return 0; u32 r = 0; for (u32 i = 0; n != i; i++, e++) { r += fn_0059fc7c(e, stub_005582d8(a), k); } return r; }
