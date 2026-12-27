#include "wkc2.h"
#include "wkc2.h"
struct V4 { int a, b, c, d; }; struct Q { u32 z[3]; V4 v; bool on; }; struct S { char z[8]; Q q; }; extern "C" void fn_000c39b0(S*);
extern "C" void fn_000d9708(S* s, bool on, V4 v) { Q* q = &s->q; q->on = on; if (on) q->v = v; fn_000c39b0(s); }
