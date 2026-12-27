#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct S; struct X; void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc61d0(S*, bool); X* fn_00282d60(S*); struct Bu; struct E;void __attribute__((noinline)) stub_002a3ec4(Bu* a, const E* b) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct S { int L; inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int ret(bool i) { return fn_00bc61d0(this, i); } };
struct E { int a[4]; }; struct Bu { char p[10]; bool b; char q[57]; }; struct W { int a, b; Bu u; }; struct Li { int a, b, n, c, d; E e[1]; const E* at(int i) const { return &e[i]; } bool ok(int i) const { if (i < 0 || i >= n) return false; return true; } }; struct X { char p[2672]; Li l; };
extern "C" int fn_002a5c80(int l) { S s(l); X* x = fn_00282d60(&s); if (!x || s.count() <= 1) return s.ret(false); int i = s.num(1); Li* t = &x->l; if (!t->ok(i)) return s.ret(false); W b; stub_002a3ec4(&b.u, t->at(i)); return s.ret(b.u.b); }
