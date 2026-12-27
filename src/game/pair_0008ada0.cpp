#include "wkc2.h"
struct E { int on, z; s16 k; char p[18]; }; struct T { int z; E* e; int y; }; struct S { char p[500]; T t[8]; T* at(int i) { return &t[i]; } };
extern "C" E* fn_0008ada0(S* s, int k, int i) { T* t = s->at(i); if (!t) return 0; E* e = t->e; if (!e) return 0; for (; e->on; e++) if (e->k == k) return e; return 0; }
