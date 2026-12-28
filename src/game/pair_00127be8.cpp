#include "wkc2.h"
struct S { char p[4972]; u8 a; char q[23]; void (*f)(); void (*g)(); char r[166]; u8 b, c; };
extern "C" {
extern "C" void fn_00127be8(s64 id, int x, S* s) { switch (id) { case 2049: if (s->f) s->f(); break; case 2050: s->b = 1; s->c = 1; break; case 2051: s->a = 1; if (s->g) s->g(); break; } }
}
