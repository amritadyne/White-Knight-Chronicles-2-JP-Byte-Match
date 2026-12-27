#include "wkc2.h"
#include "wkc2.h"
struct S; struct X; struct Y; extern "C" { void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc61f0(S*); int fn_00bc61d0(S*, u8); S* fn_00bc6100(S*); void fn_00bc62f0(S*); void fn_00bc6120(S*, const char*, int); void fn_00bc6250(S*, int); void fn_00bc6210(S*, int, int); }
struct S { int L; inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } inline int ret(bool b) { return fn_00bc61d0(this, b); } }; struct X { char p[60]; int a; void* t; };
extern "C" { static X* __attribute__((noinline)) stub_00282d60(S* p0) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static Y* __attribute__((noinline)) stub_00280248(void* p0, int p1) { Y* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00281068(Y* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_00283398(int l) { S s(l); X* x = stub_00282d60(&s); if (!x || s.count() <= 1) return s.none(); int i = s.num(1); Y* y = stub_00280248(x->t, i); if (!y) return s.none(); S* o = fn_00bc6100(&s); fn_00bc62f0(o); fn_00bc6120(o, "bitStatus", -1); fn_00bc6250(o, stub_00281068(y)); fn_00bc6210(o, -3, 0); return 1; }
