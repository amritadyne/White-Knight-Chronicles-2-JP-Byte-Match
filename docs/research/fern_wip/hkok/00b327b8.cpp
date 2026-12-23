extern "C" void stub_any();
#include "wkc2.h"
struct E { u32 a; int b; u8 c; }; struct T { u32 n; int x; E* p; u32 y; int z[2]; u32 w; u32 r;  };
u32 f(T* t, u32* a, u8* b, int* c) { u32 v = 0; *a = 0; u32 k = (t->w + 1) % t->n; if (t->r != k) { E* e = t->p + k; *c = k; *a = t->y; u32 q = e->a; *b = e->c; v = q; e->c = 0; } return v; }
// as ._Z1fP1TPjPhPi 00b327b8
