#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, __SIZE_TYPE__);
struct T { char p[76]; };
struct S { u32 a; u16 b; u16 z; u32 c; float f[28]; float k; float g, h; s16 m, n; T t; };
extern "C" void fn_001c2328(S* s) { float* f = s->f; s->a = 0; s->b = 0; for (int i = 0; i < 28; i++) *(float*)(i * 4 + (u32)f) = 1.0f; s->k = 0; s->g = 1.0f; s->h = 1.0f; s->m = -1; s->n = -1; fn_00bc2f30(&s->t, 0, 76); s->c = 0; }