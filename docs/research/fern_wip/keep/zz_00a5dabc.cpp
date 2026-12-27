#include "wkc2.h"
struct St; struct Ob { int a; u32 b; int c; s8 d; };
extern "C" { int fn_00a4163c(St*, int*); int fn_00a4176c(St*, u32*); int fn_00a4189c(St*, s8*); }
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
int f(St* s, Ob* o) { if (fn_00a4163c(s, &o->a) == 0) goto e; if (fn_00a4176c(s, &o->b) == 0) goto e; if (fn_00a4163c(s, &o->c) == 0) goto e; if (fn_00a4189c(s, &o->d) == 0) goto e; return 0; e: return -21; }
// as ._Z1fP2StP2Ob 00a5dabc
