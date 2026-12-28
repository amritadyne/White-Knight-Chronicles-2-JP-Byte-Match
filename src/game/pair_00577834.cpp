#include "wkc2.h"
extern "C" struct O { char p[52]; u16 t[32]; }; struct S { O* o; }; extern "C" { void fn_00577834(S* s, u16* a, int n) { O* o = s->o; for (int i = 0; i != n; i++) { if (i == 32) break; o->t[i] = a[i]; } } }
