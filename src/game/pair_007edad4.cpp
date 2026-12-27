#include "wkc2.h"
extern "C" void fn_00bc2f30(void*, int, u32); struct E { s16 k; u32 v; char d[128]; void clear() { k = -1; v = 0; fn_00bc2f30(d, 0, 128); } }; struct S { char z[4844]; E* e; u16 n; }; extern "C" void fn_00bc31f0(char*, const void*); 
extern "C" void fn_007edad4(S* s, u16 k, u32 v, const void* n) { s->e[s->n].clear(); s->e[s->n].k = k; s->e[s->n].v = v; fn_00bc31f0(s->e[s->n].d, n); s->n++; }
