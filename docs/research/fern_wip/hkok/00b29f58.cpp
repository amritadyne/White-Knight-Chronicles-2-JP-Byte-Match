extern "C" void stub_any();
#include "wkc2.h"
struct Sb { int n; int y[2]; unsigned long long* p[1]; }; struct T { int x[4]; Sb s; int y[176]; int k; int w[3]; u32 c; };
void f(T* t, unsigned long long v) { if (t->s.y[0] - 1 <= t->c) __asm__ volatile ("tw 31,1,1"); u32 i = t->c; t->c = i + 1; t->s.p[t->k][i] = (unsigned long long)((u32)v & 0xfffffff8u) | 6; }
// as ._Z1fP1Ty 00b29f58
