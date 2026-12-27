#include "wkc2.h"
struct Q { int k; }; struct E { int z; E* n; Q* q; }; struct H { char p[132]; E* e; int n; };
extern "C" u32 fn_00971b64(void* z, H* h) { if (!h) return 0; E* e = h->e; int n = h->n; if (n <= 0) return 0; u32 r = 0; for (int i = 0; i < n; i++) if (e) { if (e->q->k == 8) r |= 0x8000000; e = e->n; } return r; }
