#include "wkc2.h"
struct E { char p[76]; u32 a : 29, b : 1, c : 2; void set() { b = 1; } void clr() { b = 0; } }; struct S { char p[132]; E e[4]; };
extern "C" void fn_00207b90(S* s, int on, int i) { E* e = &s->e[i]; if (on) e->b = 1; else e->b = 0; }
