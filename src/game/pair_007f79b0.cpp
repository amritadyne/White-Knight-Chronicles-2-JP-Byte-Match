#include "wkc2.h"
struct D { char p[404]; u32 w; char q4[80]; float f488; }; struct R { char p[12]; int k12; }; struct S { char p[212]; u32 id[7]; }; extern "C" { void fn_0004f274(D*, u32, u32, int, int); R* fn_0004ee78(D*, u32, u32, int); }
extern "C" void fn_007f79b0(S* s, D* d, s16 v) { if (!d) return; u32 w = d->w; for (u16 i = 0; i < 7; i++) { s16 n = v + i; fn_0004f274(d, w, s->id[i], 0, 2); fn_0004ee78(d, w, s->id[i], 0)->k12 = (s16)(n / 10); fn_0004f274(d, w, s->id[i], 1, 2); fn_0004ee78(d, w, s->id[i], 1)->k12 = (s16)(n % 10); } }
