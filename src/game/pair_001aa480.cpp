#include "wkc2.h"
struct R { char p[15]; u8 n; }; struct Q { int z[2]; int h; }; struct S { Q* q; }; extern "C" R* fn_00bded8c(void*);
extern "C" u32 fn_001aa480(S* s, u16 i) { R* r = fn_00bded8c(&s->q->h); int n = r->n; u32* t = (u32*)((u32)r + n); u32 v = 0xffffffff; if (n && t) v = t[i]; return v; }
