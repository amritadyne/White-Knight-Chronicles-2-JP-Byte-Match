#include "wkc2.h"
struct E { int k, v; }; struct S { char p[96]; E* e; };
extern "C" void fn_00030724(S* s) { E* e = s->e; while (e) { if ((e--)->k == -1) break; } }
