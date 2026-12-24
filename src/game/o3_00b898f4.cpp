extern "C" void stub_any();
#include "wkc2.h"
struct Cx_00b898f4 { u32 *b, *e, *c; int (*cb)(Cx_00b898f4*, u32); }; struct A_00b898f4 { int x[5]; Cx_00b898f4* c; }; struct B_00b898f4 { char x[92]; A_00b898f4* a; }; extern B_00b898f4* g __asm__("lbl_G");
struct T_00b898f4 { int x[4]; u32 v; u32 i; };
static inline u32 sw(u32 v) { return (v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16); }
static inline void wr(Cx_00b898f4* c, u8 i, u32 v) { if (c->c + 4 > c->e) { if (c->cb(c, 4) != 0) return; } c->c[0] = 0x41d6c; c->c[1] = i << 4; c->c += 2; c->c[0] = 0x41d70; c->c[1] = sw(v); c->c += 2; }
void f_00b898f4(T_00b898f4* t) { u32 v = ++t->v; wr(g->a->c, t->i, v); }
// as ._Z10f_00b898f4P10T_00b898f4 00b898f4
