extern "C" void stub_any();
#include "wkc2.h"
struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); }; struct A { int x[5]; Cx* c; }; struct B { char x[92]; A* a; }; extern B* g __asm__("lbl_G");
struct T { int x[4]; u32 v; u32 i; };
static inline u32 sw(u32 v) { return (v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16); }
static inline void wr(Cx* c, u8 i, u32 v) { if (c->c + 4 > c->e) { if (c->cb(c, 4) != 0) return; } c->c[0] = 0x41d6c; c->c[1] = i << 4; c->c += 2; c->c[0] = 0x41d70; c->c[1] = sw(v); c->c += 2; }
void f(T* t) { u32 v = ++t->v; wr(g->a->c, t->i, v); }
// as ._Z1fP1T 00b898f4
