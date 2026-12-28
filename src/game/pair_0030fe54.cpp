#include "wkc2.h"
extern "C" struct E { int k; u32 z; E* nx; }; struct H { E* h; char p[6]; u16 n; }; extern "C" { E* fn_0030fe54(int k, H* h) { E* e = h->h; u32 n = h->n; if (!e) return 0; if (!n) return 0; for (u32 i = 0; i != n; i++, e = e->nx) if (e->k == k) return e; return 0; } }
