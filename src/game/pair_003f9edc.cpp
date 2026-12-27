#include "wkc2.h"
struct E { int a, b; }; struct S { int z; union { E e[5 * 343]; E f[5][343]; }; E* at(int a, int b, int c) { return &e[a * 343 + b * 7 + c]; } };
extern "C" E* fn_003f9edc(S* s, s16 a, s16 b, s16 c) { if ((u16)a > 4) return 0; if (c < 0) c = 0; else if (c > 5) c = 6; if (b > 3) b = 3; if (b < 0) b = 0; return (E*)&s->f[a][b * 7 + c]; }
