#include "wkc2.h"
struct S { char p[46]; u16 a, b; };
extern "C" {
extern "C" int fn_008273f0(S* a0) { S* s = (S*)a0; if (!a0) return 0; if ((s->a & 53) && !(s->a & 10)) return 1; return (s->b & 1) && !(s->b & 2); }
}
