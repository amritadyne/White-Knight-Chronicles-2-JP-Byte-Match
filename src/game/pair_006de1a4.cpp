#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, int); struct H { int a; u16 id; char p[2]; bool b8, b9, b10, b11; void init() { id = 1000; a = 0; b8 = 0; b9 = 0; b10 = 0; b11 = 0; } }; struct S { char p[36]; H x; char q[17408]; H y; char r[292]; };
extern "C" {
extern "C" void fn_006de1a4(S* s) { fn_00bc2f30(&s->y, 0, 304); fn_00bc2f30(&s->x, 0, 17420); s->y.init(); s->x.init(); }
}
