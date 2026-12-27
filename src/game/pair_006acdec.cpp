#include "wkc2.h"
struct E { E() {} char z[248]; }; struct S { char z[5480]; E e[30]; s8 n, rd; }; extern "C" { void* fn_00bc2ee0(void*, const void*, u32); void* fn_00bc2f30(void*, int, u32); }
extern "C" int fn_006acdec(S* s) { u32 c = s->n - s->rd; for (int i = 0; s->n > s->rd + i; i++) s->e[i] = s->e[s->rd + i]; for (int i = c; i < 30; i++) fn_00bc2f30(&s->e[i], 0, 248); s->n = c; s->rd = 0; }
