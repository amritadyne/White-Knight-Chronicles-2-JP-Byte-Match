#include "wkc2.h"
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
extern "C" void stub_any();
extern "C" void* fn_00bc80a0(void*, int, u32);
struct T { u32 ty, v, n; u16 a, b, c, d, e; u32 data[1]; void f(u32, u32, u32); };
#define TRAP __asm__ volatile("tw 31,1,1")
struct T_tw : T {};
void f(T* t, u32 ty, u32 n, s8 v) { T* const t_r = t; T_tw* t_r_q = (T_tw*)t_r; if (n > 8) TRAP; t_r->a = 0; t_r->c = 0; t_r->d = 0; t_r_q->e = 0; t_r->n = n; (t_r->ty) = ty; t_r->v = v; switch (ty) { case 1: t_r->a = 12; t_r->b = ty; break; case 3: t_r->c = 0; t_r->d = 12; t_r->a = 20; t_r->b = 2; break; t_r->a = 36; case 7: t_r->c = 0; t_r->d = 12; t_r_q->e = 20; t_r->b = 3; break; } fn_00bc80a0(t_r->data, 0, t_r->n * t_r->a); }
