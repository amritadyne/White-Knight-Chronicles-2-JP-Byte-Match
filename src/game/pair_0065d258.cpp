#include "wkc2.h"
struct W { char p[404]; void* o; }; struct S { char p[744]; int st; char q[17]; u8 b; }; extern "C" { extern const float g_0065d258_0; bool fn_0004ff0c(W*, void*, int); void fn_0004fbe4(W*, void*, int, float, float, int); void fn_00044044(W*, void*, int, float); }
extern "C" {
extern "C" int fn_0065d258(S* s, int, W* w) { if (!w) return 4; void* o = w->o; if (s->b) return 5; if (s->st == 0) { fn_0004fbe4(w, o, 573, 0.0f, g_0065d258_0, 4); fn_00044044(w, o, 142, 1.0f); s->st = 2; return 4; } if (s->st == 2 && !fn_0004ff0c(w, o, 573)) return 5; return 4; }
}
