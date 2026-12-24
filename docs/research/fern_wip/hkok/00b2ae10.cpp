extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_01059248(u32, u16*, int);
struct Sl { u8 b; int c; }; struct T { int x[2]; u32 q; int y[3]; u32 n; int z[145]; Sl s[16]; u32 rd, wr; int e, g; int st; };
static inline void rel(T* t, u32 i) { if (i >= t->n) { __asm__ volatile ("tw 31,1,1"); } Sl& s = t->s[i]; if (s.b) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1) != 0) { __asm__ volatile ("tw 31,1,1"); } s.b = false; } }
void f(T* t) { u32 i = t->rd == 0 ? t->n - 1 : t->rd - 1; rel(t, i); }
// as ._Z1fP1T 00b2ae10
