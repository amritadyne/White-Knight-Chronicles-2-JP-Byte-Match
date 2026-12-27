#include "wkc2.h"
#include "wkc2.h"
struct S { int k; }; typedef void (S::*F)(); struct E { int z; F f; }; extern E g_0136570c[];
extern "C" void fn_009b26d4(S* s) { int k = s->k; if (k == -1 || k > 5) return; E* e = &g_0136570c[k]; (s->*e->f)(); }
