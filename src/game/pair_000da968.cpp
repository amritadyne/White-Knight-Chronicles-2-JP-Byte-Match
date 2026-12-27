#include "wkc2.h"
#include "wkc2.h"
struct V4 { int a, b, c, d; }; struct V6 { int a, b, c, d, e, f; }; struct Q { int z[3]; V4 v; bool on; }; struct S { char z[8]; Q q; char z1[9]; u8 k; V6 w; }; extern "C" void fn_000c39b0(S*);
extern "C" void fn_000da968(S* s, V6 w, bool on, const V4* v) { Q* q = &s->q; q->on = on; if (on) q->v = *v; s->k = 1; s->w = w; fn_000c39b0(s); }
