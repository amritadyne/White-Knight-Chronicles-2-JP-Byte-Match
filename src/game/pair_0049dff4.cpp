#include "wkc2.h"
struct T { int a, z[3]; u32 hi, n; }; struct Q { char p[112]; T t[2]; char q[4000]; u8 f; }; extern Q* g_0049dff4_0;
extern "C" int fn_0049dff4() { Q* q = g_0049dff4_0; int a; u32* hi; u32* n; if (q->f) { a = q->t[1].a; hi = &q->t[1].hi; n = &q->t[1].n; } else { a = q->t[0].a; hi = &q->t[0].hi; n = &q->t[0].n; } if (a && *hi && *hi > *n) { ++*n; return 1; } return 0; }
