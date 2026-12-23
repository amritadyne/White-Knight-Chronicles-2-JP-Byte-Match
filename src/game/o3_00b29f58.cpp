extern "C" void stub_any();
#include "wkc2.h"
struct Sb_00b29f58 { int n; int y[2]; unsigned long long* p[1]; }; struct T_00b29f58 { int x[4]; Sb_00b29f58 s; int y[176]; int k; int w[3]; u32 c; };
void f_00b29f58(T_00b29f58* t, unsigned long long v) { if (t->s.y[0] - 1 <= t->c) __asm__ volatile ("tw 31,1,1"); u32 i = t->c; t->c = i + 1; t->s.p[t->k][i] = (unsigned long long)((u32)v & 0xfffffff8u) | 6; }
// as ._Z10f_00b29f58P10T_00b29f58y 00b29f58
