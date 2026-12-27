#include "wkc2.h"
struct E { int k; float t; char p[24]; }; struct H { int z; E* e; int n; };
extern "C" E* fn_00971e84(void* z, H* h, float t) { if (!h) return 0; E* r = h->e; int n = h->n; if (!r) return r; E* e = r; for (int i = 0; i < n; i++) { if (e->t > t) break; r = e; e++; } return r; }
