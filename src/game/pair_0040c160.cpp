#include "wkc2.h"
struct E { int a, b, k; char p[40]; u32 on : 1, y : 31; }; struct Q { char p[3196]; E e[64]; }; struct S { int z; Q* q; };
extern "C" E* fn_0040c160(S* s, int x, u8 b) { if (!x) b = 1; Q* q = s->q; for (int i = 0; i < 64; i++) { E* e = &q->e[i]; if (e->k == x && b == e->on) return e; if (!e->k && !e->on) break; } return 0; }
