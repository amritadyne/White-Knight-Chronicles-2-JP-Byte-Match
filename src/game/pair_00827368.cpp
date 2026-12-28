#include "wkc2.h"
struct S { char p[46]; u16 a, b; };
extern "C" {
extern "C" int fn_00827368(S* s) { S* s_;if (!s) return 0; if ((s->a & 10) && !(s->a & 53)) return 1; return (s->b & 2) && (s->b & 3) != 3; }
}
