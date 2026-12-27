#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct S; struct X; void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); void* fn_00bc6100(S*); int fn_00bc61f0(S*);X* __attribute__((noinline)) stub_00282d60(S* a) { g_any++; return (X*)g_any; }
char* __attribute__((noinline)) stub_00280248(void* a, int b) { g_any++; return (char*)g_any; }
void __attribute__((noinline)) stub_0028160c(void* a, void* b) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct S { int L; inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } };struct X { char p[64]; void* t; };
extern "C" int fn_00283d88(int l) { S s(l); X* x = stub_00282d60(&s); if (!x || s.count() <= 1) return s.none(); int i = s.num(1); char* y = stub_00280248(x->t, i); if (!y) return s.none(); stub_0028160c(fn_00bc6100(&s), y + 176); return 1; }
