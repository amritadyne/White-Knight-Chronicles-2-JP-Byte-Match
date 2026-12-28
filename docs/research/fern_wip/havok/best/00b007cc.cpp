#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc80a0(void*, int, u32);
struct T { u32 ty, v, n; u16 a, b, c, d, e; u32 data[1]; void f(u32, u32, u32); };
#define TRAP __asm__ volatile("tw 31,1,1")
void f(T* t, u8 ty, u8 n, u32 v) { t->ty = ty; if (n > 8) TRAP; t->n = n; t->v = v; t->c = 0; t->d = 0; t->e = 0; t->a = 0; switch (ty) { case 1: t->a = 12; t->b = 1; break; case 3: t->c = 0; t->d = 12; t->a = 20; t->b = 2; break; case 7: t->c = 0; t->a = 36; t->d = 12; t->e = 20; t->b = 3; break; } fn_00bc80a0(t->data, 0, t->n * t->a); }
// as ._Z1fP1Tjjj 00b007cc
