#include "wkc2.h"
#include "wkc2.h"
struct E { int z[2]; int h; int z1[2]; int n; }; struct S { char p0[12]; void* p; };
extern "C" { E* fn_00993bec(void*); void fn_00bc8a50(u32); void fn_00993e3c(E*); }
extern "C" int fn_009947cc(S* s) { E* e = fn_00993bec(s->p); if (!e) return 0; e->n--; if (e->n <= 0) { if (-1 != e->h) fn_00bc8a50(e->h); fn_00993e3c(e); } return 1; }
