#include "wkc2.h"
extern "C" struct O { char p[3944]; u64 a; u32 b; u8 c; }; struct S { u32 z; u32 o; }; extern "C" { void fn_0041dda0(S* s, u64* a, u32* b, u8* c) { O* o = (O*)s->o; if (!o) return; u64 x = o->a; u32 y = o->b; u8 z = o->c; *a = x; *b = y; *c = z; } }
