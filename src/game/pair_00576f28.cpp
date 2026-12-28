#include "wkc2.h"
struct C4 { u16 a, b, c, d; }; struct B { char p[20212]; C4 c[80]; };
extern "C" {
extern "C" void fn_00576f28(B** s, u32 i, C4* v) { B* b = *s; if (i > 79) return; b->c[i] = *v; }
}
