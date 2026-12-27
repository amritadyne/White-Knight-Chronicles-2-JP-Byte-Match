#include "wkc2.h"
#include "wkc2.h"
extern "C" { extern u32 g_any; struct S; struct X; void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc6190(S*); int fn_00bc61f0(S*); int fn_00bc61d0(S*, u8); X* fn_00282d60(S*); struct Y; Y* fn_00280248(void*, int); X* __attribute__((noinline)) stub_00282d60(S* a) { g_any++; return (X*)g_any; } Y* __attribute__((noinline)) stub_00280248(void* a, int b) { g_any++; return (Y*)g_any; } }
struct S { int L; inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } inline int zz() { return fn_00bc6190(this); } inline int ret(bool b) { return fn_00bc61d0(this, b); } };
struct X { char p[64]; void* t; }; struct Y { char p[57]; u8 b; };
extern "C" int fn_002834b8(int l) { S s(l); X* x = stub_00282d60(&s); if (!x || s.count() <= 1) return s.none(); int i = s.num(1); Y* y = stub_00280248(x->t, i); if (!y) return s.none(); y->b = s.count() > 2 ? s.num(2) : 0; return s.zz(); }
