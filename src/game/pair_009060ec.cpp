#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct X { u32 z; void* v; }; struct O; struct S { char f0[36]; O* o; char f1[408]; int k448; int st; u32 f; char f2[534]; bool b994; }; struct O { char p[10224]; u16 h10224; }; extern "C" { void fn_008fae3c(O*, D*, int, int, float); void fn_008fb084(O*); void fn_008f823c(O*); u8 fn_00bcba30(D*, u32, u32); u8 fn_008f6db8(O*); void fn_008faa70(O*, bool, bool); void fn_008fe67c(O*, u16); }
extern "C" static void __attribute__((noinline)) stub_00905904(S* p0, D* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static u8 __attribute__((noinline)) stub_009058dc(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_009060ec(S* s, void*, D1* d) { if (d) { D* e = d; u32 w = d->w; stub_00905904(s, e); int st = s->st;
if (st == 0) { if (!s->b994) { fn_008fe67c(s->o, s->o->h10224); fn_008fae3c(s->o, e, 122, 0, 1.0f); }
if (stub_009058dc(s)) fn_008faa70(s->o, s->k448 != 10, s->k448 != 0); s->b994 = 0; fn_008fae3c(s->o, e, 45, 0, 1.0f); fn_008fae3c(s->o, e, 66, 0, 1.0f); fn_008fae3c(s->o, e, 128, 1, 1.0f); fn_008fae3c(s->o, e, 98, 1, 1.0f); fn_008fb084(s->o); if (s->k448 == 10 || s->k448 == 11) fn_008f823c(s->o); s->st = 1; return 2; }
if (st == 1) { if (!fn_00bcba30(e, w, 122)) s->st = 2; return 2; }
if (st == 2) { s->st = 0; if (fn_008f6db8(s->o)) { s->f |= 64; return 4; } return 3; } return 3; } return 2; }
