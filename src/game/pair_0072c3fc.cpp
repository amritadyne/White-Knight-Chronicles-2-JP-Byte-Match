#include "wkc2.h"
struct S { char p[120]; int a; u32 b, c; u16 n; char q[2134]; bool on; }; struct W { char p[404]; void* id; }; extern "C" void fn_00053060(W*, void*, u32);
extern "C" {
extern "C" int fn_0072c3fc(S* s, const W* w_) { W* w = (W*)w_; if (!w_) return 0; void* id = w_->id; if (!s->on) return 1; fn_00053060(w, id, s->a); for (int i = 0; i < s->n; i++) { fn_00053060(w, id, s->b + i); fn_00053060(w, id, s->c + i); } s->on = 0; return 1; }
}
