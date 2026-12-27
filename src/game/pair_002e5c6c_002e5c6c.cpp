#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct O;O* __attribute__((noinline)) stub_002e4124(void*) { g_any++; return (O*)g_any; }
O* __attribute__((noinline)) stub_002e3f84(void*) { g_any++; return (O*)g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct O { virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); virtual void f7(); virtual void f8(); virtual void f9(); virtual void f10(); virtual void f11(); virtual void f12(); virtual void f13(); virtual void f14(); virtual void f15(); virtual void f16(); virtual void f17(); virtual void f18(); virtual void f19(); virtual void f20(); virtual void f21(); virtual void f22(); virtual void f23(); virtual void f24(); virtual void f25(); virtual void f26(); virtual void f27(); virtual void f28(); virtual void f29(); virtual void f30(); virtual void f31(); virtual void f32(); virtual void f33(); virtual void f34(); virtual void f35(); virtual void f36(); virtual void f37(); virtual void f38(); virtual void f39(); virtual void f40(); virtual void f41(); virtual void f42(); virtual void f43(); virtual void f44(); virtual int rd(u32* p, u32 n); };
extern "C" u32 fn_002e5c6c(void* a, u32* p, u32 n) { if (!p || !n) return 0; u32 r = 0; O* o = stub_002e4124(a); if (o) r = o->rd(p, n); O* q = stub_002e3f84(a); if (q) r += q->rd(p + r, n - r); return r; }
