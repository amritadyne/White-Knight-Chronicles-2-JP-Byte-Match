#include "wkc2.h"
// A pool made of a base array of 112-byte records and six parallel arrays, allocated from the creator's heap.
struct K_00bde430 { char* a; u32 b, c; K_00bde430(int) __asm__("fn_0002b48c"); };
struct Rec_00bde430 { char c[112]; };
extern "C" void* fn_0002b9a0(K_00bde430, u32, int);
struct Cfg_00bde430 { int tag; u32 z; void* w; u16 n; bool ext; };
struct Pb_00bde430 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void destroy(); void* ff; void* cnt; int tag; Rec_00bde430* a; u16* w;
  int init(const Cfg_00bde430* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec_00bde430*)fn_0002b9a0(K_00bde430(c->tag), c->n * 112 & ~15, 0); if (!a) return 0; } tag = c->tag; ff = 0; cnt = (void*)(u32)c->n; w = (u16*)c->w; return 1; } };
struct P_00bde430 : Pb_00bde430 { void *a_, *b_, *c_, *d_, *e_, *g_; bool he() const { return !(a_ || b_ || c_ || d_ || e_ || g_); } };
#define KILL ((void (*)(long long))((void**)*(void**)p)[3])(h)
extern "C" int fn_00bde430(P_00bde430* q, const Cfg_00bde430* c) {
  P_00bde430* p = q;
  long long h = (u32)p;
  if (p->he() && p->Pb_00bde430::init(c)) {
    p->a_ = fn_0002b9a0(K_00bde430(c->tag), c->n * 16, 0); p->b_ = fn_0002b9a0(K_00bde430(c->tag), c->n * 16, 0); p->c_ = fn_0002b9a0(K_00bde430(c->tag), c->n * 16, 0); p->d_ = fn_0002b9a0(K_00bde430(c->tag), c->n * 16, 0); p->e_ = fn_0002b9a0(K_00bde430(c->tag), c->n * 4, 0); p->g_ = fn_0002b9a0(K_00bde430(c->tag), c->n * 1, 0);
    if (!p->a_) { KILL; return 0; } if (!p->b_) { KILL; return 0; } if (!p->c_) { KILL; return 0; } if (!p->d_) { KILL; return 0; } if (!p->e_) { KILL; return 0; } if (!p->g_) { KILL; return 0; }
    return 1;
  }
  return 0;
}
// as .fn_00bde430 00bde430
