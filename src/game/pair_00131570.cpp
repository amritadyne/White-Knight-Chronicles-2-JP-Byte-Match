#include "wkc2.h"
struct E { u16 h; int b, c, d; }; struct S { char p[85936]; E e[24]; };
extern "C" void fn_00131570(S* s, u16 a, int b, int c, int d) { for (int i = 0; i < 24; i++) { if (s->e[i].h == 0) { s->e[i].h = a; s->e[i].b = b; s->e[i].c = c; s->e[i].d = d; break; } } }
