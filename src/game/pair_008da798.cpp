#include "wkc2.h"
extern "C" struct W { char p[404]; void* v; }; struct S { char p[124]; u32 h; }; extern "C" { u8 fn_00bc8150(void*, void*, u32); int fn_008da798(S* s, int, W* w) { if (w) return fn_00bc8150(w, w->v, s->h) ? 4 : 5; return 1; } }
