#include "wkc2_ref.h"

extern "C" void fn_00035cc0(u32);
extern "C" void fn_000c0304(void*);
struct T_006a5f9c { char p[272]; int st; char q[12]; int h; int z[2]; int a, b; char w[500]; Res r; };
extern "C" void fn_006a5f9c(T_006a5f9c* t) { if (t->h != -1) { fn_00035cc0(t->h); t->a = -1; t->b = -1; t->h = -1; } fn_000c0304(t); Res& r = t->r; if (r.p) r = Res(); t->st = 0; }
// as .fn_006a5f9c 006a5f9c
