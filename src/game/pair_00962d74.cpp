#include "wkc2.h"
struct E { u32* p; int z; }; struct S { int a; int i; u32 n; E e[4]; u32* g() { return e[i >> 1].p; } };
extern "C" int fn_00962d74(S* s, int x) { u32* p = s->g(); u32 n = s->n; for (u32 i = 0; i < n; i++) if (p[i] == x) p[i] = 0; return 1; }
