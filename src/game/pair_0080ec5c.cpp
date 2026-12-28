#include "wkc2.h"
#include "wkc2.h"
struct N { int z; N* nx; N* pv; }; struct S { char p0[6204]; N* hd; N* fr; char p1[234]; s16 n; };
extern "C" { static void __attribute__((noinline)) stub_0080e9a4(N* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" int fn_0080ec5c(S* s, N* n) { if (!n) return 0; N* pv = n->pv; N* nx = n->nx; if (pv) pv->nx = nx; if (nx) nx->pv = pv; if (!pv) s->hd = nx; stub_0080e9a4(n); n->nx = s->fr; if (s->fr) s->fr->pv = n; s->fr = n; s->n--; if (s->n <= 0) s->n = 0; return 1; }
