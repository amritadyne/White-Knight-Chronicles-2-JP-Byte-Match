#include "wkc2.h"
#include "wkc2.h"
struct O5 { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(); virtual void g(); virtual void h(); virtual void i(); }; struct E { O5* o; }; struct N { N* pv; N* nx; E* e; }; struct L5 { char z[3076]; N* hd; }; struct S { char p0[19980]; L5 l; };
extern "C" { static u8 __attribute__((noinline)) stub_009874ec(S* p0, O5* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00981cf8(L5* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" int fn_00987aa0(S* s) { L5* l = &s->l; N* n = l->hd; while (n) { E* e = n->e; N* nx = n->nx; if (e) { O5* o = e->o; if (o && stub_009874ec(s, o)) o->i(); } n = nx; } stub_00981cf8(l); return 1; }
