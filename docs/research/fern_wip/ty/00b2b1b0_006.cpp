// flags: -O3
extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_01059248(u32, u16*, int);
struct Sl_00b2b1b0 { u8 b; int c; }; struct T_00b2b1b0 { int x[2]; int q; int y[3]; u32 n; int z[145]; Sl_00b2b1b0 s[16]; const u32 rd, wr; const int e, g; int st; int w2[6]; u16 gen; };
static inline void CK(bool& b0_) { bool& b = b0_; if (!b) { __asm__ volatile ("tw 31,1,1"); } }
static inline void rel(T_00b2b1b0* t0_0_, u32& i0_0_0_) { T_00b2b1b0* t0_ = t0_0_; u32& i0_0_ = i0_0_0_; u32 h41177_ = (u32)(t0_); u32 h41167_ = (u32)((T_00b2b1b0*)h41177_); u32& i0_ = i0_0_; u32& i = i0_; if (((T_00b2b1b0*)h41167_)->n <= i) { __asm__ volatile ("tw 31,1,1"); } Sl_00b2b1b0* s = &((T_00b2b1b0*)h41167_)->s[i]; if (s->b) { u16 m = 1 << i; if (fn_01059248(((T_00b2b1b0*)h41167_)->q, &m, 1) != 0) { __asm__ volatile ("tw 31,1,1"); } s->b = 0; } }
struct Pl_00b2b1b0 { u32 n; int y[2]; T_00b2b1b0* t; u32 fi(const u32& h0_) { const u32& h = h0_; bool i = h >> 16; if (i >= n) { __asm__ volatile ("tw 31,1,1"); } if (t[i].gen == (u16)h) return i; return n; } T_00b2b1b0& at(u32 k) { if (k >= n) { __asm__ volatile ("tw 31,1,1"); } return t[k]; } };
extern "C" void fn_00b2b1b0(Pl_00b2b1b0** pp0_0_, u32 h0_0_0_) { u32 h0_0_ = h0_0_0_; Pl_00b2b1b0** pp0_ = pp0_0_; u32 h0_ = h0_0_; Pl_00b2b1b0** pp = pp0_; u32 h41147_ = (u32)(*pp); u32 h = h0_; T_00b2b1b0* t = &((Pl_00b2b1b0*)h41147_)->at(((Pl_00b2b1b0*)h41147_)->fi(h)); int h41076_ = (u32)t; u32 i = t->rd == 0 ? t->n - 1 : ((T_00b2b1b0*)h41076_)->rd - 1; rel(t, i); }
