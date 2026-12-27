#include "wkc2.h"
#include "wkc2.h"
struct T9 { int a[10]; }; extern const T9 g_011bb798[]; struct S { char p0[8360]; int f; };

extern "C" int fn_008f5428(S* s) { T9 t = g_011bb798[0]; int m = 0; for (int* p = t.a; *p; p++) m |= *p; return (s->f & m) != 0; }
