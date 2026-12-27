#include "wkc2.h"
#include "wkc2.h"
struct E { int id; char p[12]; u8 st; }; struct G { char p[16656]; int r; }; struct A { char p[24]; int id; char q[8]; G* g; }; struct M { char p[24]; int err; int res; };
extern "C" { static E* __attribute__((noinline)) stub_0011d320(G* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_0011d428(G* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_0011de24(M* m, int z, A* a) { G* g = a->g; E* e = stub_0011d320(g, 7); if (e && e->id == a->id) { if (!m) { stub_0011d428(g, 0, 4420); e->st = 0; } else if (m->err == 0) { g->r = m->res; e->st = 1; } else if (m->err == -975) { stub_0011d428(g, 0, 4421); e->st = -4; } else { stub_0011d428(g, 0, 4420); e->st = 0; } } }
