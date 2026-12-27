#include "wkc2.h"
struct E { char p[36]; int k; int v; char q[20]; u64 t; bool a : 1; bool b : 1; u64 c : 62; };
extern "C" u32 fn_00127498(void* s, E* e, u64 now, int f) { if (e) { if (!e->a) return 2 & 3; if (e->k == 0) return (e->v == 0) & 3; if (e->k == 1) { if (f == 0 && e->t + 600000000 < now) { e->a = 0; e->b = 0; return 2 & 3; } return !e->b & 3; } } return 3; }
