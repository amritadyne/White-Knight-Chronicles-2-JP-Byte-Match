#include "wkc2.h"
struct K164; struct W0 { char p[702]; u8 b702; }; struct GG { W0* k0; char p[160]; K164* k164; }; extern GG* g_014fae3c; struct Q1; struct Hv; extern Hv* g_01550c20;
extern "C" u8 fn_0094f87c(K164*);
extern "C" void fn_00b636c8(u32, u32, float);
extern "C" void fn_000efd70();
extern "C" void fn_00b06f18(Hv*);
extern "C" void fn_00b06f1c(Hv*);
extern "C" void fn_00b08484(Hv*, void*, int);
extern "C" void fn_0093f4c4(u32, void*, u8);
struct Pr { int b; int* o; int g() const { return *o + b; } }; struct Nd { u32 k0; Pr p; }; struct Pq { int* a; int b; }; struct O { char p[184]; Pq q184; char p1[260]; char c452[28840]; Nd* k29292; u32* k29296; u32 k29300; }; extern O* g_0150c460; struct L { u32 a; u32* b; void* c; void* d; };
extern "C" int fn_009447a0() { if (fn_0094f87c(g_014fae3c->k164)) { O* o = g_0150c460; u8 b = g_014fae3c->k0->b702; if (o->k29296 && o->k29300) { u32 r = 0; Nd* n = o->k29292; if (n) r = n->p.g(); fn_00b636c8(r, *o->k29296, 1.0f); L l; l.a = o->k29300; l.b = o->k29296; l.c = (void*)fn_000efd70; l.d = 0; Hv* h = g_01550c20; fn_00b06f18(h); fn_00b08484(h, &l, 1); fn_00b06f1c(h); } Pq* q = &o->q184; fn_0093f4c4(*q->a + q->b, o->c452, b + 1); } return 0; }
