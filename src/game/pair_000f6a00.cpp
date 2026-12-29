#include "wkc2.h"
struct S { u32 z0, a4, z8, a12, z16, a20, z24, a28, a32, a36, z40[8]; char m[6552]; u32 b0:16; u32 b1:1, b11:1, b12:1; u32 b2:13; u32 c6628, c6632; char q[14272]; u32 d20908, d12, d16, d20; u32 z24a; volatile u32 e28, e32, e36; u32 f0:1; u32 f:1; u32 g:30; }; extern "C" { void fn_00142b0c(char*); }
extern "C" {
void fn_000f6a00(S* s) { fn_00142b0c(s->m); s->b1 = 0; s->b11 = 0; s->b12 = 0; s->f = 0; s->a4 = 0; s->a12 = 0; s->a20 = 0; s->a28 = 0; s->a32 = 0; s->a36 = 0; s->d16 = 0; s->d20 = 0; s->d20908 = 0; s->d12 = 0; s->c6628 = 0; s->c6632 = 0; s->e32 = 256; s->e36 = 256; s->e28 = 256; }
}
