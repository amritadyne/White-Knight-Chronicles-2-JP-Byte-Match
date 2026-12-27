#include "wkc2.h"
struct E { char p[16]; int k; char q[40]; }; struct T { E* e; }; struct H { char p[16]; int n; T* t; E* get(int i) { if (!t || !t->e) return 0; return &t->e[i]; } };
extern "C" E* fn_000195f4(void* z, H* h, int k) { if (!h) return 0; for (int i = 0; i < h->n; i++) { E* e = h->get(i); if (e) if (e->k == k) return e; } return 0; }
