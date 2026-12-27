#include "wkc2.h"
struct E { int k; float t; int z[6]; }; struct H { int z; E* e; int n; };
extern "C" E* fn_00971e0c(void* z, const H* h, float v) { E* e = 0; if (h) { int n = h->n; e = h->e; E* last = e + n - 1; if (!e) return last; for (int i = 0; i < n; i++, e++) if (e->t > v) return e; return last; } return 0; }
