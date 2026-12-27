#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc80a0(void*, int, u32);
struct T { u32 ty, v, n; u16 a, b, c, d, e; u32 data[1]; void f(u32, u32, u32); };
#define TRAP __asm__ volatile("tw 31,1,1")
struct T_tw : T {};
void f(T* t, u8 ty, u8 n, u32 v) { T_tw* t_q = (T_tw*)t; t_q->ty = ty; if (n > 8) TRAP; t_q->n = n; t_q->v = v; t_q->c = 0; t_q->d = 0; t_q->e = 0; t_q->a = 0; switch (ty) { case 1: t_q->a = 12; t_q->b = 1; break; case 3: t_q->c = 0; t_q->d = 12; t_q->a = 20; t_q->b = 2; break; case 7: t_q->c = 0; t_q->a = 36; t_q->d = 12; t_q->e = 20; t_q->b = 3; break; } fn_00bc80a0(t_q->data, 0, t_q->n * t_q->a); }
