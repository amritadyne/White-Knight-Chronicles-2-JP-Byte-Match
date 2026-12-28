#include "wkc2.h"
struct E { u32 z; int k; char p[28]; }; struct GT { u8 n; char q[3]; E e[8]; }; static GT g; 
extern "C" {
extern "C" E* fn_000f3864(int k) { E* b = g.e; for (u8 i = 0; i < g.n; i++) if (b[i].k == k) return &b[i]; return 0; }
}
