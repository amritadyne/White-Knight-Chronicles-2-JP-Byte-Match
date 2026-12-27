#include "wkc2.h"
#include "wkc2.h"
struct D { char p0[4]; int id; char p1[1328]; int pa; };
struct E { D* d; }; struct N { N* pv; N* nx; E* e; }; struct S { char p0[23056]; N* hd; };
extern "C" { static void __attribute__((noinline)) stub_00985f9c(S* p0, E* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_00986104(S* s, E* a) { if (!a) return; D* d = a->d; if (!d) return; int id = d->id; N* n = s->hd; while (n) { E* e = n->e; N* nx = n->nx; if (e && e->d && e->d->pa == id) stub_00985f9c(s, e, 0); n = nx; } }
