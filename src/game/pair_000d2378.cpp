#include "wkc2.h"
struct S { char p[168]; short a[4]; };
extern "C" {
extern "C" void fn_000d2378(S* s, short a, short b, short c, short d) { s->a[0] = a; s->a[1] = b; s->a[2] = c; s->a[3] = d; for (int i = 0; i < 4; i++) { short v = s->a[i]; if ((v < 0 && ({ const __typeof__((v)+0)& a_ = v; a_ != (-1000); })) || v > 4096) { s->a[0] = -1000; s->a[1] = -1000; s->a[2] = -1000; s->a[3] = -1000; return; } } }
}
