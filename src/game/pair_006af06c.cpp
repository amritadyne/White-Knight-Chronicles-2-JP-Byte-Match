#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct Q { char p[8]; int k; }; extern "C" Q* fn_00043548(void*, int); struct S { char p[1000]; char m[13472]; int a[8]; }; extern "C" int fn_006af06c(S* s, int i) { Q* q = fn_00043548(s->m, s->a[i]); return q ? !id(q->k != 1) : 0; }
