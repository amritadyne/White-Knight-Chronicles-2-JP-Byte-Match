#include "wkc2.h"
extern "C" struct C2 { u32 a, b; };
struct Rc; extern "C" { void fn_00bc3740(Rc*); void fn_00bc37a0(Rc*); }
struct Rp { Rc* p; void operator=(const Rp& o) { if (this != &o) { if (p) { fn_00bc3740(p); p = 0; } p = o.p; if (p) fn_00bc37a0(p); } } };
struct Rs { char z[8]; Rp a, b; };
struct V4 { float x, y, z, w; };
struct It { virtual void v0(); virtual void v1(); virtual void v2(); void* z; float x, y; char z1[8]; float f24, f28; V4 c; float f48, f52; u32 z56; float f60, f64; bool b68, b69; char z2[6]; Rp r0, r1; char z9[128]; };

struct Mg { char z0[48]; It it[15]; char z[12]; int z3240; u16 n; };
extern "C" { int fn_00041b4c(C2*); const char* fn_00041bd0(C2*); float fn_00041b94(C2*); void* fn_000c4b8c(void*, int); }
extern "C" __attribute__((noinline)) void stub_004ce1ec(void*, It*, const char*) { __asm__ volatile (""); }
struct Ga { char z[100]; void* f100; }; extern Ga* g_014a54b8; struct Gb { u32 z; Mg* m; }; extern Gb g_014faec8;
extern "C" int fn_004ce2c8(C2* s) { Mg* m = g_014faec8.m; It* t = &m->it[m->n];
t->x = fn_00041b4c(s++) * 2.0f; t->y = fn_00041b4c(s++) * 2.0f; const char* nm = fn_00041bd0(s++); V4* c = &t->c; c->x = fn_00041b4c(s++) / 255.0f; c->y = fn_00041b4c(s++) / 255.0f; c->z = fn_00041b4c(s++) / 255.0f; c->w = fn_00041b4c(s++) / 255.0f; t->f52 = fn_00041b94(s); t->f48 = 1.0f; t->f64 = 0; t->b68 = 0; t->b69 = 0; t->f24 = 0; t->f28 = 0; t->f60 = 0; stub_004ce1ec(g_014faec8.m, t, nm); g_014faec8.m->n++; Rs* q = (Rs*)fn_000c4b8c(g_014a54b8->f100, 1); t->r0 = q->a; t->r1 = q->b; t->v2(); return 1; }