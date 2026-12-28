#include "wkc2.h"
struct S { char p[292]; u32 a; char q[108]; float t; char r[6]; bool on; }; struct G { char p[64]; void* o; }; extern "C" { extern G* g_000deec4_0; int fn_00bc3930(void*, int) __attribute__((pure)); void fn_00bc3920(void*, int, int); }
extern "C" {
extern "C" void fn_000deec4(S* s) { void* o = g_000deec4_0->o; s->on = 0; if (o && fn_00bc3930(o, 6321) == 2) { s->a = 1; fn_00bc3920(o, 6321, 3); } s->t = 2.0f; }
}
