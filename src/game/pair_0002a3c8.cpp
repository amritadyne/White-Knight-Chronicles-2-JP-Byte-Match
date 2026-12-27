#include "wkc2.h"
#include "wkc2.h"
struct E { u32 x, y; char z[40]; }; struct T { char z0[64]; E e[7]; char z1[16]; u8 bits, n; bool has(u8 i) const { return (bits >> (u8)(7 - i)) & 1; } }; struct S { char z[24]; T* t; };
extern "C" u8 fn_0002a3c8(T* t, u32 a, u32 b) { u32 n = t->n; u8 i; for (i = 0; i < n; i++) if (((t->bits >> (u8)(7 - i)) & 1) && t->e[i].x == b && t->e[i].y == a) break; return i; }
