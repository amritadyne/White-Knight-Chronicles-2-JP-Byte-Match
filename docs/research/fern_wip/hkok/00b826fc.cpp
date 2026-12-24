extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ct { u32* beg; u32* end; u32* cur; int (*cb)(Ct*, u32); };
struct T { u32 z[5]; u32 a, b, c, d, e, f; }; struct P3 { u32 z[5]; Ct* c; }; struct Gs { u32 z[2]; u32 i; T* t; P3* p; }; extern Gs G_ __asm__("lbl_G");
static inline void TA(Ct* c, const u8 i, u8 s, u8 t, u8 r, u8 u, u8 z, u8 g) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* q = c->cur; q[0] = 0x40000 | (0x1a08 + i * 32); q[1] = (s ) | ((t ) << 8) | ((u ) << 12) | ((r ) << 16) | ((g ) << 20) | ((z ) << 28); c->cur += 2; }
static inline void go(Ct* c, u32 i, T* t) { TA(c, i, t->a, t->b, t->c, t->d, t->e, t->f); }
static inline void go2(Ct* c, u32 i, const T& t) { TA(c, i, t.a, t.b, t.c, t.d, t.e, t.f); }
void f() { T* t = G_.t; TA(G_.p->c, G_.i, t->a, t->b, t->c, t->d, t->e, t->f); }
// as ._Z1fv 00b826fc
