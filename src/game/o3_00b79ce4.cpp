extern "C" void stub_any();
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
#include "wkc2.h"
extern "C" void stub_any();
struct Ct_00b79ce4 { u32* beg; u32* end; u32* cur; int (*cb)(Ct_00b79ce4*, u32); };
static inline void w1(Ct_00b79ce4* c, u32 a, u32 b) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* q = c->cur; q[0] = a; q[1] = b; c->cur += 2; }
struct Cx_00b79ce4; extern Cx_00b79ce4* gc __asm__("lbl_015502b0");
extern "C" { void fn_00bce100(Cx_00b79ce4*, u8); void fn_00bce110(Cx_00b79ce4*, u32, u32); void fn_00b82594(void*); void fn_00b83ecc(void*); void fn_00b83b18(void*); void fn_00b8313c(void*); }
struct P3_00b79ce4 { u32 z[5]; Ct_00b79ce4* c; u32 h[20]; u32 h2[4]; }; struct Q1_00b79ce4 { u64 z[3]; u64 q; };
struct T_00b79ce4 { char z[40]; u32 w40; char z2[53-44]; bool b53; char z3[92-54]; P3_00b79ce4* a; P3_00b79ce4* b; P3_00b79ce4* c; Q1_00b79ce4* d; u32 z108; u64 q112;  };
void f_00b79ce4(T_00b79ce4* t) { t->b53 = 1; fn_00bce100(gc, (t->w40 & 1) << 1); fn_00b82594(t->c->h); fn_00b83ecc(t->b->h); fn_00b83b18(t->a->h); fn_00b8313c(t->a->h2); t->d->q = 0; t->q112 = 0;  w1(t->a->c, 0x41db0, 0xffff); w1(t->a->c, 0x41dac, 1); w1(t->a->c, 0x41d7c, 0xffff0001); fn_00bce110(gc, 0, 1); }
// as ._Z10f_00b79ce4P10T_00b79ce4 00b79ce4
