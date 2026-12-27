#include "wkc2.h"
extern "C" { u8 fn_0004ff0c(void*, u32, u32); struct S { char p[36]; u32 k; }; struct W { char p[408]; u32 v; };
extern "C" int fn_007d217c(S* s, int, W* w) { int r = 3; if (w) r = (u8)fn_0004ff0c(w, w->v, s->k) ? 4 : 5; return r; } }
