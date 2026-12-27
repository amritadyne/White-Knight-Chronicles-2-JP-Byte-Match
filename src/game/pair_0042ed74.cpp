#include "wkc2.h"
struct E { u32 a, b, c; }; struct S { int z; u32 e; int y; u32 n; };
extern "C" u32 fn_0042ed74(S* a0, u32 a1, u32 a2) { u32 found = 0; if (!a0->n) return 0; u32 r = a0->e;
 for (int i = 0; i < a0->n; i++, r += 12) if (((E*)r)->a == a1) if (a2 == 0 || ((E*)r)->b == a2) { found = r; break; } return found; }
