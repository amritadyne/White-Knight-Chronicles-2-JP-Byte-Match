#include "wkc2.h"
struct V { u16 v[8]; }; struct S { char p[2214]; V v; };
extern "C" {
extern "C" void fn_0072c000(S* s, V v) { s->v = v; }
}
