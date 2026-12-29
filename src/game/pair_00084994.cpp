#include "wkc2.h"
struct Li; struct Nd { Nd* pv; Nd* nx; Li* l; u32 k12; u32 k16[7]; u32 k44; u32 k48; u32 k52, k56, k60; void clr() { pv = 0; nx = 0; l = 0; k12 = 0; } }; struct Li { u32 k0; Nd* hd; Nd* tl; u16 cnt; u16 pw; void rem(Nd* x) { if (hd == x) hd = x->nx; if (tl == x) tl = x->pv; if (x->pv) x->pv->nx = x->nx; if (x->nx) x->nx->pv = x->pv; x->pv = 0; x->nx = 0; x->l = 0; x->k12 = 0; --cnt; pw = 1; while (cnt > pw) pw <<= 1; for (Nd* n = hd; n; n = n->nx) ; } };
struct S { char p[72]; Li l72; Li l88; }; struct X { char p[32]; u32 k32; };
extern "C" static void __attribute__((noinline)) stub_00082df0(S* p0, Nd* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
struct O { u32 a[15]; u32 k60; }; extern "C" static void __attribute__((noinline)) stub_000845a8(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" int fn_00084994(S* s, Nd* x) { if (!x) return 0; Li* l = &s->l88; O* o = (O*)x->k16; if (x->l == l) l->rem(x);   o->k60 = 0; stub_000845a8(o); stub_00082df0(s, x, 1); return 1; }
