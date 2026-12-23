extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void* fn_00bc47a0(u32); void fn_010566a4(void*, u32); void* fn_00bc47b0(void*, void*); void stub_any(); }
struct Q { int a[3]; Q(void*) __asm__("stub_000c37d4"); void* operator new(__SIZE_TYPE__ n) { return fn_00bc47a0(n); } void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } };
__attribute__((noinline)) Q::Q(void*) { stub_any(); }
struct T { int a; Res r; };
extern void* G_g;
extern "C" void fn_000c3a38(T* t) { Res& r = t->r; if (r.p) return; r = Res(fn_00bc47b0(G_g, new Q(t))); }
// as .fn_000c3a38 000c3a38
