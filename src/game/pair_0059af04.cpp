#include "wkc2.h"
struct E { u32 z; u32 on; u16 k; char p[22]; }; struct S { E* b; u32 z; E* e; };
extern "C" {
extern "C" u32 fn_0059af04(S* s, u16 k, int m) { u32 n = 0; if (({ int y_ = m; y_; }) == 0) for (E* e = s->b; s->e > e; e++) if (e->on) n += e->k == (u16)k; return n; }
}
