#include "wkc2.h"
extern "C" struct E { E() {} u8 b; char z[163]; }; struct S { u32 a; E e[100]; }; extern "C" int fn_003f4320(S* s, int k, u8 m) { E* e = s->e; u8 c; c = 0; for (s64 i = 0; i < 100; i++, e++) { __typeof__(e->b) x_0 = e->b; if (x_0 == k) { if (m == c) return (s16)i; c = 1 + c; }} return -1;}
