#include "wkc2.h"
struct K { u8 a, b; char p[10]; }; struct R { u32 z; u8 n; K* k; }; struct S { void** vt; char p[28]; u32 id; K* k; }; struct Q { char p[96]; void* h; }; struct RR { u32 z[2]; Q* q; }; struct GG { char p[108]; RR* r; }; extern "C" { extern GG* g_003b9838_0; R* fn_0044a004(void*, u32); }
extern "C" {
extern "C" void fn_003b9838(S* s, u32 id) {  s->id = id; s->k = 0; R* r = fn_0044a004(g_003b9838_0->r->q->h, id); if (!r) return; u32 v = ((u32 (*)(S*, int))s->vt[118])(s, 3); K* he1_ = r->k; K* k = he1_; for (int i = r->n; i; i--, k++) if (k->b >= v && k->a <= v) break; s->k = k;  }
}
