// flags: -O3
extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_01059248(u32, u16*, int);
struct Sl_00b2b1b0 { u8 b; int c; }; struct T_00b2b1b0 { int x[2]; u32 q; int y[3]; u32 n; int z[145]; Sl_00b2b1b0 s[16]; u32 rd, wr; int e, g; int st; int w2[6]; u16 gen; };
static inline void CK(bool b) { if (!b) { __asm__ volatile ("tw 31,1,1"); } }
static inline void rel(T_00b2b1b0* t, u32 i) { if (t->n <= i) { __asm__ volatile ("tw 31,1,1"); } Sl_00b2b1b0* s = &t->s[i]; if (s->b) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1) != 0) { __asm__ volatile ("tw 31,1,1"); } s->b = 0; } }
struct Pl_00b2b1b0 { u32 n; int y[2]; T_00b2b1b0* t; u32 fi(u32 h) { u32 i = h >> 16; if (i >= n) { __asm__ volatile ("tw 31,1,1"); } if (t[i].gen == (u16)h) return i; return n; } T_00b2b1b0& at(u32 k) { if (k >= n) { __asm__ volatile ("tw 31,1,1"); } return t[k]; } };
extern "C" void fn_00b2b1b0(Pl_00b2b1b0** pp, u32 h) { Pl_00b2b1b0* p = *pp; T_00b2b1b0* t = &p->at(p->fi(h)); u32 i = t->rd == 0 ? t->n - 1 : t->rd - 1; rel(t, i); }
