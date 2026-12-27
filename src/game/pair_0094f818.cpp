#include "wkc2.h"
struct S { char p[204]; int f; };
extern "C" int fn_0094f818(S* s) { int t[4] = {1, 2, 64, 0}; int m = 0; for (int* p = t; *p; p++) m |= *p; return (s->f & m) != 0; }
