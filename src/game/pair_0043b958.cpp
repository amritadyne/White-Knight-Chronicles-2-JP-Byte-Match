#include "wkc2.h"
struct E { char z[18]; u16 id; char z2[36]; }; struct C { char z[4]; E* p; char z1[4]; u32 n; };
extern "C" E* fn_0043b958(C* c, u8 id) { E* e = c->p; if (e) { for (u32 i = 0; i < c->n; i++) { if (e) if (e->id == id) return e; e += 1; } } return 0; }
