#include "wkc2.h"
struct S { char p[340]; short k; }; struct W { char p[404]; u32 v; }; extern "C" void fn_0004dfc8(void*, u32, int, int, int); 
extern "C" void fn_0073aff4(S* s, W* w, s16 k) { u32 v = w->v; fn_0004dfc8(w, v, 424, 1, 0); fn_0004dfc8(w, v, 425, 1, 0); fn_0004dfc8(w, v, 426, 1, 0); if (s->k == -1) fn_0004dfc8(w, v, 424, 1, 1); else if ((s16)k == 4) fn_0004dfc8(w, v, 425, 1, 1); else fn_0004dfc8(w, v, 426, 1, 1); }
