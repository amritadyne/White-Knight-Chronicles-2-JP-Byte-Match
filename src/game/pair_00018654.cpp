#include "wkc2.h"
struct E { int k; char p[68]; }; struct S { char p[276]; E e[64]; int n; }; extern "C" void fn_00bc2ee0(void*, const void*, u32); 
extern "C" int fn_00018654(S* s, const E* e) { for (int i = 0; i < 64; i++) if (!s->e[i].k) { s->e[i] = *e; s->n++; return 1; } return 0; }
