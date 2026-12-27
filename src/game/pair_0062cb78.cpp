#include "wkc2.h"
static inline int i(int x) { return x; }
struct S { char p[464]; u32 a : 1; u32 z : 2, c : 1, b : 1, y : 3, d : 1, x : 23; };
extern "C" int fn_0062cb78(S* s, u8* o) { if (i(s->b) || i(s->a) || i(s->c) || i(s->d)) *o = 1; return 1; }
