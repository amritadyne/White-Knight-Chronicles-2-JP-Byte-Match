#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

struct PP { u32 off; u32* h; }; struct X { u32 z[2]; char* p; }; struct RR { u32** h; u32 off; }; struct E { X* x; ZE0_ p; u32 y; u32** h; u32 off; }; struct P2 { E** e; }; struct O { char p[290]; u16 n; P2* q; char r[16]; O* nx; }; struct S { char p[11684]; O* o; }; extern "C" void fn_00bc5a30(u32, u32, float);
extern "C" {
void fn_002c07d0(S* s, float f) { for (O* o = s->o; o; o = o->nx) { if (o->q) { E* e = *o->q->e; for (u32 i = 0; i < o->n; i++) { PP* b = (PP*)(e[i].x->p + 4); e[i].p = (ZE0_)(**e[i].h + e[i].off); fn_00bc5a30(*b->h + b->off, e[i].p, f); } } } }
}
