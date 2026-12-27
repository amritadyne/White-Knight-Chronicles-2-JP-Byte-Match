#include "wkc2.h"
struct X { char p[44]; u32 id; }; struct W { char p[40]; u32 id; }; struct S { char p[19456]; X* x[256]; u32 n; };
extern "C" int fn_009a5e4c(S* s, W* w) { if (w) { u32 id = ((W*)w)->id; for (u32 i = 0; i < s->n; i++) { if (s->x[i] && s->x[i]->id == id) return 1; } } return 0; }
