#include "wkc2.h"
struct M { char p[208]; u32 f; }; struct O { char p[1248]; u32 a; char q[84]; u32 id; }; struct N { u32 z; N* nx; O** o; }; struct A { u32 z; u32 id; char p[48]; M* m; }; struct S { char p[23056]; N* h; }; extern "C" void fn_00bcceb0(O*, int); extern "C" static int __attribute__((noinline)) stub_009874ec(S* p0, O* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_009879b4(S* s, const A* a_) { A* a = (A*)a_; if (!a) return 0; N* x; for (N* n = s->h; n; n = x) { x = n->nx; O** p = n->o; if (p) { O* o = *p; if (o->id == a->id) { if (o->a && (a->m->f & 4)) fn_00bcceb0(o, 1); stub_009874ec(s, o); } } } return 1; }
}
