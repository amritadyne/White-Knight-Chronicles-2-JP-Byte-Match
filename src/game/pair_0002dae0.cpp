#include "wkc2.h"
extern "C" struct S { u32 a, b, c, d, e, f, g; }; struct S2 { int a; u32 b; u16 c; }; struct S3 { volatile u32 a; }; extern "C" { void fn_0002dae0(S* s) { s->e = 0; s->f = 0; s->g = 0; s->d = 0; s->a = 0; s->b = 0; s->c = 0; ((S2*)s)->a = 4096; ((S2*)s)->c = 256; } }
