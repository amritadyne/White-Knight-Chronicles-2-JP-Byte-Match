#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct Ob { virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); virtual void f7(); virtual void f8(); virtual void f9(); virtual void f10(); virtual void f11(); virtual void f12(); virtual void go(); char p[25]; bool f; }; struct E { Ob* o; int w; u16 i; u16 z; }; struct T { E* e; }; struct C { u16 n; char p[10]; T* t; E* last() const { return n ? &t->e[n - 1] : 0; } }; struct A { char p[36]; C c; };
extern "C" void fn_00518fdc(A* a) { C* c = &a->c; for (E* e = c->last(); e; e = e->i ? &c->t->e[e->i - 1] : 0) { Ob* o = e->o; if (o->f) { o->go(); fn_00518fdc((A*)o); } } }
