extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ct_00b82aa4 { u32* beg; u32* end; u32* cur; int (*cb)(Ct_00b82aa4*, u32); };
struct Tx_00b82aa4 { u8 fmt, mip, dim, cube; u32 remap; u16 w, h, d; u8 loc, pad; u32 pitch, off; };
struct T_00b82aa4 { u32 z[19]; Tx_00b82aa4* t; }; struct P3_00b82aa4 { u32 z[5]; Ct_00b82aa4* c; }; struct Gs_00b82aa4 { u32 z[2]; u32 i; T_00b82aa4* t; P3_00b82aa4* p; }; extern Gs_00b82aa4 G_ __asm__("lbl_G");
static inline void ST(Ct_00b82aa4* c, const u8 i, const Tx_00b82aa4* t) { if (c->cur + 9 > c->end) { if (c->cb(c, 9) != 0) return; } const u32 v_o = t->off; u32 lo = t->loc + 1 | 8; const u32 v_f = (lo | (t->fmt << 8)) | ((t->cube << 2) | (t->dim << 4) | (t->mip << 16)); const u32 v_m = t->remap; const u32 v_r = (t->h) | ((t->w) << 16); const u32 v_p = (t->pitch) | ((t->d) << 20); u32* q = c->cur; q[0] = (2 << 18) | (0x1a00 + i * 32); q[1] = v_o; q[2] = v_f; c->cur += 3; q = c->cur; q[0] = (1 << 18) | (0x1a18 + i * 32); q[1] = v_r; c->cur += 2; q = c->cur; q[0] = (1 << 18) | (0x1840 + i * 4); q[1] = v_p; c->cur += 2; q = c->cur; q[0] = (1 << 18) | (0x1a10 + i * 32); q[1] = v_m; c->cur += 2; }
void f_00b82aa4() { if (G_.t->t) ST(G_.p->c, G_.i, G_.t->t); }
// as ._Z10f_00b82aa4v 00b82aa4
