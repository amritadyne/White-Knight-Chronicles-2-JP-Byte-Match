#include "wkc2.h"
struct E { int a, b; }; struct H { char p[10]; u8 n; char q[9]; E* e; };
extern "C" int fn_0049db70(void* z, H* h, int a, int b) { if (!h || !h->e || !h->n) return 0; E* e = h->e; for (u32 i = 0; i < h->n; i++, e++) if (!e->a) { e->a = a; e->b = b; return 1; } return 0; }
