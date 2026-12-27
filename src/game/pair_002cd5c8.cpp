#include "wkc2.h"
struct P { u16** x; }; struct S { char p0[284]; P* p; u16 n; }; struct T { char p[12]; u16 k; };
extern "C" void fn_002cd5c8(S* s, const T* t) { u16* p = s->p ? *s->p->x : 0; for (int i = 0; i != s->n; i++) if (p[i] == t->k) return; p[s->n++] = t->k; }
