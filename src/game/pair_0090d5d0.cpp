#include "wkc2.h"
extern "C" void fn_00bc80a0(void*, int, u32); struct B { u8 b[16]; void ini() { b[0] = 0; b[1] = 0; b[2] = 0; b[3] = 0; b[4] = 0; b[5] = 0; b[6] = 0; b[7] = 0; b[8] = 0; b[9] = 0; b[10] = 0; b[11] = 0; b[12] = 0; b[13] = 0; b[14] = 0; b[15] = 0; } }; struct T { u16 h[5]; char m[1536]; u8 f; B b; void ini() { h[0] = 0; h[1] = 0; h[2] = 0; h[3] = 0; h[4] = 0; f = 0; b.ini(); fn_00bc80a0(m, 0, 1536); } }; struct S { char p[36]; T t; };
extern "C" void fn_0090d5d0(S* s) { s->t.ini(); }
