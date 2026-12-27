#include "wkc2.h"
#include "wkc2.h"
enum R { R0, R1, R2, R3 }; struct H { char z[16]; int st; char q[32]; u32 a, b; }; struct S { int z; H* h; }; extern "C" { char* fn_00086cdc(void*); void fn_0007c3d0(char*, char*, int, int); }
extern "C" R fn_00197dbc(S* s, void* x, R k) { if (k != 1) return R3; H* h = s->h; if (h->st != 0 || h->a >= h->b) return R0; fn_0007c3d0(h->q, fn_00086cdc(x), 32, 0); h->st = 1; return R1; }
