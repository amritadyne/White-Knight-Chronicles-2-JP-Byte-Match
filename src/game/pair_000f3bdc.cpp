#include "wkc2.h"
struct E { int z; u32 k; char p[40]; }; struct S { char p[6636]; E e[128]; };
extern "C" E* fn_000f3bdc(S* s, u32 x) { u32 best = 0xffffffff; int n = -1; for (int i = 0; i < 128; i++) { u32 k = s->e[i].k; if (k > x && k < best) { best = k; n = i; } } return n < 0 ? 0 : &s->e[n]; }
