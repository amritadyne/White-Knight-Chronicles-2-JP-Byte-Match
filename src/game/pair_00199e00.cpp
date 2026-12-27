#include "wkc2.h"
#include "wkc2.h"
struct E { int z[2]; int a, b; char z1[124]; }; struct P1 { int z[2]; E* e; }; struct O5 { P1* p; void* a; void* b; void* c; int st; u8 f[32]; int i; int z; char m[4]; }; struct S { int z; O5* o; };
extern "C" { static void* __attribute__((noinline)) stub_001986f8(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { int fn_0018f430(E*, void*, void*, void*, void*); void fn_0018adfc(void*); }
extern "C" bool fn_00199e00(S* s) { O5* o = s->o; bool r = false; if (o->st == 1) { E* e = &o->p->e[o->i]; fn_0018f430(e, o->b, o->c, stub_001986f8(o->a, o->f), o->m); if (e->a && e->b) { o->i++; r = true; } } o->st = 0; o->f[0] = 0; fn_0018adfc(o->m); return r;}
