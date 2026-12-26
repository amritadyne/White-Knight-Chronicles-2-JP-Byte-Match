extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32);
struct M3 { float f[12]; }; struct A { M3* p; u32 n; }; struct D { int x[4]; A a; }; struct Sk { char x[2660]; u32 n; char y[14]; bool d; }; struct T { char x[720]; Sk s; char y[312]; char m[3072]; };
void f(T* t, D* d) { A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; u32 k = n * 48; if (n) fn_00bc8580(t->m, a->p, k); k = k & ~15; }
// as ._Z1fP1TP1D 00b4130c
