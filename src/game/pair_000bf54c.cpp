#include "wkc2.h"
struct E { int id; int st; }; struct S { char p[12]; E e[4][8]; };
extern "C" {
extern "C" int fn_000bf54c(S* s, int k, int id) { if (k > 3) return 0; E* e = s->e[k]; for (int i = 0; i < 8 && e->st; i++, e++) { if (e->id == id) { e->st = 2; return 1; } } return 0; }
}
