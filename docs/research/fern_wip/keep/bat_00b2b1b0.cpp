#include "wkc2.h"
extern "C" int fn_01059248(u32, u16*, int);
struct Sl { u8 b; u32 c; }; struct T { int x[2]; int q; int y[3]; u32 n; int z[145]; Sl s[16]; u32 rd, wr; int e, g; s8 st; int w2[6]; u16 gen; };
static inline void CK(s8 b) { if (!b) { __asm__ volatile ("tw 31,1,1"); } }
static inline void rel(T* t, u32 i) { if (t->n <= i) { __asm__ volatile ("tw 31,1,1"); } Sl* s = &t->s[i]; if (s->b) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1) != 0) { __asm__ volatile ("tw 31,1,1"); } s->b = 0; } }
struct Pl { u32 n; int y[2]; T* t; u32 fi(u32 h) { bool i = h >> 16; if (i >= n) { __asm__ volatile ("tw 31,1,1"); } if (t[i].gen == (u16)h) return i; return n; } T& at(u32 k) { if (k >= n) { __asm__ volatile ("tw 31,1,1"); } return t[k]; } };
struct Ph { Pl* p; };
void f(Ph* pp, s8 h) {  T* t = &pp->p->at(pp->p->fi(h)); rel(t, ((t->rd ? t->rd : t->n) - 1)); }
// as ._Z1fP2Phj 00b2b1b0
