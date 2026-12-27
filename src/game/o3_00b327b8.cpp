extern "C" void stub_any();
#include "wkc2.h"
struct E_00b327b8 { u32 a; int b; u8 c; }; struct T_00b327b8 { u32 n; int x; E_00b327b8* p; u32 y; int z[2]; u32 w; u32 r;  };
u32 f_00b327b8(T_00b327b8* t, u32* a, u8* b, int* c) { u32 v = 0; *a = 0; u32 k = (t->w + 1) % t->n; if (t->r != k) { E_00b327b8* e = t->p + k; *c = k; *a = t->y; u32 q = e->a; *b = e->c; v = q; e->c = 0; } return v; }
// as ._Z10f_00b327b8P10T_00b327b8PjPhPi 00b327b8
