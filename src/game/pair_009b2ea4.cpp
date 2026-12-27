#include "wkc2.h"
struct Q { union { struct { int a, x, y, z, d, w, e, u; }; u64 q[4]; }; void clr() { q[0] = 0; q[1] = 0; q[2] = 0; q[3] = 0; } }; struct S { int k, z; Q v; };
extern "C" int fn_009b2ea4(S* s, int a, int b) { if (s->k != -1) return 0; s->k = 1; s->v.clr(); s->v.a = 1; s->v.e = a; s->v.d = b; return 1; }
