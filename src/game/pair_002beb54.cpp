#include "wkc2.h"
#include "wkc2.h"
struct E { char z[8]; u16 k; char z1[302]; E* nx; }; struct S { char p0[11060]; void* a; char p1[620]; E* h; };
extern "C" { u16 fn_002d82b4(void*); int fn_002d8af0(void*, u16); }
extern "C" E* fn_002beb54(S* s, int id) { __typeof__(s->a) x_1 = s->a; if (x_1 == 0) return 0; u16 n = fn_002d82b4(s->a); for (E* e = s->h; e; e = e->nx) { u32 x_0 = e->k; if (x_0 < n && fn_002d8af0(s->a, e->k) == id) return e;} return 0;}
