#include "wkc2.h"
struct E { u16 a, b, c; }; struct T { u8 k; char p[7]; u16 a; E e[40]; }; struct S { T* t; };
extern "C" u32 fn_0059a28c(S* s, u16* o) { T* t = s->t; u32 n = 0; if (t->k == 0) { o[n++] = t->a; } if (t->k == 2) { for (int i = 0; i < 40; i++) if (t->e[i].a) o[n++] = t->e[i].a; } return n; }
