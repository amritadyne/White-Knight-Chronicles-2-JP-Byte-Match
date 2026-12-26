extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32);
struct M3_00b4130c { float f[12]; }; struct A_00b4130c { M3_00b4130c* p; u32 n; }; struct D_00b4130c { int x[4]; A_00b4130c a; }; struct Sk_00b4130c { char x[2660]; u32 n; char y[14]; bool d; }; struct T_00b4130c { char x[720]; Sk_00b4130c s; char y[312]; char m[3072]; };
void f_00b4130c(T_00b4130c* t, D_00b4130c* d) { A_00b4130c* a = &d->a; Sk_00b4130c* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; u32 k = n * 48; if (n) fn_00bc8580(t->m, a->p, k); k = k & ~15; }
// as ._Z10f_00b4130cP10T_00b4130cP10D_00b4130c 00b4130c
