#include "wkc2.h"
struct E { char p[56]; u16 a, b, c, d; char q[12]; void set(u16 n) { u16 m = 13; if (n <= 12) m = n; b = m; d = n; } }; struct S { char p[44]; E e[2]; char q[40]; u16 n; char r[78514]; u16 n2; };
extern "C" {
extern "C" void fn_007b31b4(S* s, int i) { E* e = &s->e[i]; if (i == 0) e->set(s->n); else if (i == 1) e->set(s->n2); }
}
