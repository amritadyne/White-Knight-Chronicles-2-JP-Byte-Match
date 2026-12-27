#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct Q { char p[6]; s16 a, b; }; struct S { char p[8]; Q* q; char r[136]; u32 h; }; extern "C" int fn_00035700(u32); extern "C" int fn_003c8738(S* s) { if (!s->q) return 0; if (s->q->a < 0 && s->q->b < 0) { if (s->h == (u32)-1) return 0; return !id(fn_00035700(s->h) != 6); } return 1; }
