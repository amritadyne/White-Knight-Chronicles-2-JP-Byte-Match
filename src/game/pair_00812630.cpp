#include "wkc2.h"
struct W { char p[404]; void* o; }; struct S { char p[44]; void* m; char q[984]; int st; u32 z[6]; u32 id; }; extern "C" { bool fn_0081605c(void*, int); bool fn_0004ff0c(W*, void*, u32); void fn_0004fbe4(W*, void*, u32, float, float, int); }
extern "C" {
extern "C" int fn_00812630(S* s, int, W* w) { if (!w) return 2; void* o = w->o; if (!fn_0081605c(s->m, 0)) return 2; switch (s->st) { case 2: if (!fn_0004ff0c(w, o, s->id)) { s->st = 3; return 2; } break; case 1: fn_0004fbe4(w, o, s->id, 1.0f, 0.2f, 1); s->st = 2; return 2; case 3: s->st = 7; return 3; } if (s->st == 7) return 3; return 2; }
}
