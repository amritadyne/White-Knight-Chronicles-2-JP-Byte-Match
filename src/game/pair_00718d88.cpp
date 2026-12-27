#include "wkc2.h"
struct B { char p[93956]; }; struct D { char p[187912]; int k; }; struct Q { char p[544]; D* d; }; struct S { char p[44]; Q* q; char r[41523]; u8 f; bool is() { if (f == 0) return 1; return 0; } }; extern "C" { void* fn_00bc2f30(void*, int, u32); int fn_00011208(void*, void*, u32); u16 fn_006ae770(Q*, void*, int); }
extern "C" int fn_00718d88(S* s) { char l[36864] __attribute__((aligned(8))); fn_00bc2f30(l, 0, 36864); fn_00011208(&((B*)s->q->d)[s->q->d->k], l, 36864); if (!fn_006ae770(s->q, l, 0)) return 0; return s->is() ? 0 : 1; }
