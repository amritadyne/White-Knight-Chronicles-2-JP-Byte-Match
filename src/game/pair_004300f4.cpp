#include "wkc2.h"
struct E { int a; int b[3]; }; struct S { char p[16]; E* e; int q; u32 n; };
extern "C" u32 fn_004300f4(S* s, int k) { for (u32 i = 0; (u32)i < s->n; i++) { E* e = &s->e[i]; if (e->a == k) return i; } return -1; }
