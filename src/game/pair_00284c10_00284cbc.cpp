#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Bf { u32 c[4]; }; int fn_00bc6180(Bf*, void*); int fn_00bc60e0(Bf*); int fn_00bc6190(Bf*); int fn_00bc61f0(Bf*);void* __attribute__((noinline)) stub_00282d60(Bf* a) { g_any++; return (void*)g_any; }
void __attribute__((noinline)) stub_00281358(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" int fn_00284cbc(void* a) { Bf b; fn_00bc6180(&b, a); void* p = stub_00282d60(&b); if (p == 0 || fn_00bc60e0(&b) <= 1) return fn_00bc61f0(&b); stub_00281358(p); return fn_00bc6190(&b); }
