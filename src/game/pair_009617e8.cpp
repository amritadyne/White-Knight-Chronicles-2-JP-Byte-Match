#include "wkc2.h"
struct S { char p[96]; u32 v; };
extern "C" {
extern "C" void fn_009617e8(S* s) { u32 v = s->v + 16; s->v = v >= 0x3ffffff ? 0x3000000 : v < 0x3000000 ? 0x3000000 : v; }
}
