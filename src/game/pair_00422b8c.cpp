#include "wkc2.h"
#include "wkc2.h"
struct E24 { char z[24]; }; struct E { void* a; E24* t; u8 b; }; struct S { char z[44]; E24* t; int z1; E* e; int z2[2]; int k; int j; }; extern S* g_014faa08; extern "C" u32 fn_00041b4c(void*);
extern "C" { static u8 __attribute__((noinline)) stub_00421d20(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void* __attribute__((noinline)) stub_00421ee0(S* p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" int fn_00422b8c(void* v) { if (!stub_00421d20(g_014faa08)) return 0; void* id = (void*)fn_00041b4c(v); E* e = &g_014faa08->e[g_014faa08->j]; void* r = stub_00421ee0(g_014faa08, id, 1); S* s = g_014faa08; e->t = &s->t[s->k]; e->b = 0; e->a = r; return 1; }
