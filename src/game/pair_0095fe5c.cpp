#include "wkc2.h"
#include "wkc2.h"
struct E { void* a; u32 z : 3; u32 b : 1; u32 z1 : 28; }; struct N { N() {} bool z[64]; u64 m; N* nx; }; struct S { u8 z; N* hd; int z1[2]; E e[31]; };
extern "C" int fn_0095fe5c(S* s) { E* q; q = &s->e[0];  for (int i = 0; i < 31; i++, q++) if (q->a) q->b = 1; for (N* n = s->hd; n; n = n->nx) for (u32 i = 0; 31 > i; i++) if (n->m & (1 << i)) s->e[i].b = 0; return 1;}
