extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_01059248(u32, u16*, int);
struct Sl_00b2ad24 { bool b; int c; }; struct T_00b2ad24 { int x[2]; u32 q; int y[3]; u32 n; int z[145]; Sl_00b2ad24 s[16]; u32 rd, wr; int e, g; int st; int w2[6]; u16 gen; };
static inline void CK(bool b) { if (!b) { __asm__ volatile ("tw 31,1,1"); } }
static inline void rel(T_00b2ad24* t, u32 i) { CK(i < t->n); Sl_00b2ad24* s = &t->s[i]; if (s->b) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1) != 0) { __asm__ volatile ("tw 31,1,1"); } s->b = 0; } }
void f_00b2ad24(T_00b2ad24* t) { u32* w_ = &t->wr; u32 q569 = t->rd; u32* r_ = &q569; if (*w_ == *r_) { rel(t, t->wr); t->wr = (t->wr + 1) % t->n; } t->st = 0; }
// as ._Z10f_00b2ad24P10T_00b2ad24 00b2ad24
