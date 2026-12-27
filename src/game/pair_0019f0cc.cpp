#include "wkc2.h"
extern "C" struct E { int a, b, k, c; }; struct S { E e[16]; }; extern "C" int fn_0019f0cc(S* s) { for (int i = 0; i < 16; i++) { if (s->e[i].k != 0) return i; } return -1; }
