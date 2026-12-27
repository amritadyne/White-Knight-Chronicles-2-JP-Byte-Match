#include "wkc2.h"
struct E { int a, b, c; u32 f; char p[20]; }; struct S { char p[524]; E e[256]; };
extern "C" s16 fn_00982268(S* s) { s16 n = 0; E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (e->f & 1) n++; return n; }
