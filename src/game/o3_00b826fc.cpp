extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ct_00b826fc { u32* beg; u32* end; u32* cur; int (*cb)(Ct_00b826fc*, u32); };
struct T_00b826fc { u32 z[5]; u32 a, b, c, d, e, f; }; struct P3_00b826fc { u32 z[5]; Ct_00b826fc* c; }; struct Gs_00b826fc { u32 z[2]; u32 i; T_00b826fc* t; P3_00b826fc* p; }; extern Gs_00b826fc G_ __asm__("lbl_G");
static inline void TA(Ct_00b826fc* c, const u8 i, u8 s, u8 t, u8 r, u8 u, u8 z, u8 g) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* q = c->cur; q[0] = 0x40000 | (0x1a08 + i * 32); q[1] = (s ) | ((t ) << 8) | ((u ) << 12) | ((r ) << 16) | ((g ) << 20) | ((z ) << 28); c->cur += 2; }
static inline void go(Ct_00b826fc* c, u32 i, T_00b826fc* t) { TA(c, i, t->a, t->b, t->c, t->d, t->e, t->f); }
static inline void go2(Ct_00b826fc* c, u32 i, const T_00b826fc& t) { TA(c, i, t.a, t.b, t.c, t.d, t.e, t.f); }
void f_00b826fc() { T_00b826fc* t = G_.t; TA(G_.p->c, G_.i, t->a, t->b, t->c, t->d, t->e, t->f); }
// as ._Z10f_00b826fcv 00b826fc
