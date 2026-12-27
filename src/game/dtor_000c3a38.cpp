extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void* fn_00bc47a0(u32); void fn_010566a4(void*, u32); void* fn_00bc47b0(void*, void*); void stub_any(); }
struct stub_Q_000c3a38 { int a[3]; stub_Q_000c3a38(void*) __asm__("stub_000c37d4"); void* operator new(__SIZE_TYPE__ n) { return fn_00bc47a0(n); } void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } };
__attribute__((noinline)) stub_Q_000c3a38::stub_Q_000c3a38(void*) { stub_any(); }
struct T_000c3a38 { int a; Res r; };
extern void* G_g;
extern "C" void fn_000c3a38(T_000c3a38* t) { Res& r = t->r; if (r.p) return; r = Res(fn_00bc47b0(G_g, new stub_Q_000c3a38(t))); }
// as .fn_000c3a38 000c3a38
