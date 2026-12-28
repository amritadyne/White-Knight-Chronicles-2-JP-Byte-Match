#include "wkc2.h"
struct W { char p[404]; void* o; }; struct S { char p[196]; int a; u32 z; int b; int st; }; extern "C" { bool fn_00bc8150(W*, void*, u32); void fn_00bc8160(W*, void*, u32, float); }
extern "C" {
extern "C" int fn_00852a2c(S* s, int, W* w) { if (!w) return 2; void* o = w->o; if (s->st == 1) { s->st = 2; fn_00bc8160(w, o, (u32)(s->a), 1.0f); fn_00bc8160(w, o, (u32)(s->b), 1.0f); } else if (s->st == 2) { if (!fn_00bc8150(w, o, (u32)(s->b))) s->st = 3; } if (s->st == 3) { s->st = 1; return 3; } return 2; }
}
