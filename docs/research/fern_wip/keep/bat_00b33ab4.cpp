#include "wkc2.h"
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*);
struct E { int v; int y; u8 b; }; struct T { int n; s8 y; E* e; u32 id; int z[2]; u32 rd, wr; int lk[4]; };
u32 f(T* t, u32* a, u8* b, u32* i) { fn_0105af08(t->lk, 0); *a = 0; u32 r = 0; u32 j = (1 + t->rd) % t->n; if (j != t->wr) { E* e = &t->e[j]; *i = j; *a = t->id; u32 v = e->v; *b = e->b; s8 q193 = e->b; q193 = 0; r = v; } fn_0105af28(t->lk); return r; }
// as ._Z1fP1TPjPhS1_ 00b33ab4
