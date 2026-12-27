#include "wkc2.h"
extern "C" struct E { char p[32]; E* n; int z; }; struct S { E e[256]; E* h; int t; int n; }; extern "C" void fn_005246f0(S* s) { s->h = s->e; s->t = 0; for (int i = 0; i < 255; i++) s->e[i].n = &s->e[i + 1]; s->e[255].n = 0; s->n = 256; }
