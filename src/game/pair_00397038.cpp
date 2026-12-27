#include "wkc2.h"
struct E { int z[3]; u32 v; }; struct S { virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); virtual void f7(); virtual void f8(); virtual void f9(); virtual void f10(); virtual void f11(); virtual void f12(); virtual void f13(); virtual void f14(); virtual void f15(); virtual void f16(); virtual E* f17(int); char p[4860]; u8 k; };
extern "C" u64 fn_00397038(S* s) { u64 v = 0; E* e = s->f17(0); if (e) v = e->v | ((u64)s->k << 32); return v; }
