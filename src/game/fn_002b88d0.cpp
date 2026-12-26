#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" void fn_00035cc0(u32);
extern "C" u32 fn_000357a8(int);
extern "C" void fn_00036144(const char*, u32);
extern "C" char* fn_00035a44(const char*);
extern "C" void fn_00bc31f0(void*, const char*);
struct N { const char *a, *b, *c, *d; };
struct A { char p[6428]; Res f0, f1; char n0[32]; Res f2[3]; char n1[32]; char n2[32]; char n3[44]; u32 h; };
extern "C" void fn_002b88d0(A* t, const N& n) { if (t->h != -1U) { fn_00035cc0(t->h); t->f0 = Res(); t->f1 = Res(); for (s64 i = 0; i < 3; i++) t->f2[i] = Res(); } t->h = fn_000357a8(255); if (n.a && *n.a) { fn_00036144(n.a, t->h); fn_00bc31f0(t->n0, fn_00035a44(n.a)); } if (n.b && *n.b) { fn_00036144(n.b, t->h); fn_00bc31f0(t->n1, fn_00035a44(n.b)); } if (n.c && *n.c) { fn_00036144(n.c, t->h); fn_00bc31f0(t->n2, fn_00035a44(n.c)); } if (n.d && *n.d) { fn_00036144(n.d, t->h); fn_00bc31f0(t->n3, fn_00035a44(n.d)); } }
