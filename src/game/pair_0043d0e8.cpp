#include "wkc2.h"
struct P4 { u16 t[4]; void clr() { t[0] = 0; t[1] = 0; t[2] = 0; t[3] = 0; } }; struct S { u32 a, b, c, d; P4 e; u32 g, h; }; extern "C" extern u32 g_0043d0e8_0;
extern "C" {
extern "C" void fn_0043d0e8(S* s) { s->a = 0; s->b = 0; g_0043d0e8_0 = 0; s->c = 0; s->d = 0; s->e.clr(); s->g = 0; s->h = 0; }
}
