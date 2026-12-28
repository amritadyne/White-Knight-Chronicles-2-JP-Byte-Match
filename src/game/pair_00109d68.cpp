#include "wkc2.h"
struct T { char p[2376]; char q[4]; }; struct Q2 { char p[2560]; int n; }; struct GG { char p[132]; T* t; }; extern "C" { extern GG* g_00109d68_0; int fn_00129564(T*, s64*); int fn_00127530(Q2*, u32, s64, int); }
extern "C" {
extern "C" int fn_00109d68() { T* t = g_00109d68_0->t; Q2* q = (Q2*)t->q; int n = q->n; s64 v; bool ok = fn_00129564(t, &v) >= 0; if (n == 0) return ok; if (!ok) return 0; for (int i = 0; i != n; i++) if (fn_00127530(q, i, v, 0) == 2) return 0; return 1; }
}
