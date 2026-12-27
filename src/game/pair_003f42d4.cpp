#include "wkc2.h"
extern "C" struct E { u8 b; char z[163]; }; struct S { int a; E e[100]; }; extern "C" E* fn_003f42d4(S* s, int k, u8 m) { u8 c = 0; E* e = s->e; for (int i = 0; i < 100; i++, e++) { if (e->b == k) { if (c == m) return e; c++; } } return 0; }
