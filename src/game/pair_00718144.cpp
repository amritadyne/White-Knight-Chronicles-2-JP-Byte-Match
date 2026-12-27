#include "wkc2.h"
struct E { u8 b; char p[433]; }; struct S { char p[41571]; E e[5]; };
extern "C" u16 fn_00718144(S* s) { u16 n = 0; for (int i = 0; i < 5; i++) if (s->e[i].b) n++; return n; }
