#include "wkc2.h"
struct E { int y, a, z, f; int q[5]; }; struct S { char p[524]; E e[256]; };
extern "C" int fn_00982dec(S* s) { E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (e->a && !(e->f & 1)) return 0; return 1; }
