#include "wkc2.h"
#include "wkc2.h"
struct S { char z[8]; void* o; char z1[30]; u8 on; int k; char z2[184]; u8 m; }; extern "C" { void fn_00bc3fc0(S*, int, int, int); void fn_00bc4100(void*, S*, int, int); }
extern "C" void fn_000ace00(S* s) { if (s->m == 4 && s->on == 1 && s->k == 0x10016) return; fn_00bc3fc0(s, 4, 1, 0); s->k = 0x10016; s->on = 1; if (s->o) fn_00bc4100(s->o, s, 0, 1); }
