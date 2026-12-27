#include "wkc2.h"
static inline bool id(bool b) { return b; }
static inline int no(bool b) { return b ? 0 : 1; }
#define NO(x) (id(x) ? 0 : 1)
extern "C" u16 fn_006ae770(void*, void*, int); struct S { char p[44]; void* h; char q[336]; char m[64]; s16 k; }; extern "C" int fn_007c5f18(S* s) { if (s->k == -1) return 0; return NO(fn_006ae770(s->h, s->m, 0) == 0); }
