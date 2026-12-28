#include "wkc2.h"
struct S { int a0; u32 a4, a8, a12; bool a16, a17; bool a18; u8 z; u32 a20; int a24; }; extern "C" void fn_00035ad4(u32);
extern "C" {
extern "C" void fn_000368d4(S* s, bool f) { if (f && s->a24 != -1) { fn_00035ad4(s->a24); s->a24 = -1; } s->a18 = 1; s->a24 = -1; s->a20 = 0; s->a17 = 0; s->a16 = 0; s->a12 = 0; s->a8 = 0; s->a4 = 0; s->a0 = -1; }
}
