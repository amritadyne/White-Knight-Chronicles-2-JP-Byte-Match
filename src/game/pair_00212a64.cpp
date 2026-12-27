#include "wkc2.h"
struct Q { char p[48]; u32 k; }; struct E { Q* q; int z; u8 c; char p[15]; E* n; }; struct T { char p[172]; u32 k; }; struct O { const T* a; E* b; u8 on; };
extern "C" int fn_00212a64(void* z, E* e, const T* t, O* o) { for (; e; e = e->n) if (e->q->k == t->k) { o->on = 1; o->a = t; o->b = e; e->c++; return 1; } return 0; }
