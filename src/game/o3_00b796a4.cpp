extern "C" void stub_any();
#include "wkc2.h"
struct Cx_00b796a4 { u32 *b, *e, *c; int (*cb)(Cx_00b796a4*, u32); }; extern Cx_00b796a4* g __asm__("lbl_G");
extern "C" void fn_00ae33f8(Cx_00b796a4*);
struct T_00b796a4 { int x[12]; u32 v; bool k; };
static inline u32 sw(u32 v) { return (v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16); }
static inline void wr(Cx_00b796a4* c, u8 i, u32 v) { if (c->c + 4 > c->e) { if (c->cb(c, 4) != 0) return; } c->c[0] = 0x41d6c; c->c[1] = i << 4; c->c += 2; c->c[0] = 0x41d70; c->c[1] = sw(v); c->c += 2; }
void f_00b796a4(T_00b796a4* t) { u32 v = ++t->v; wr(g, 72, v); fn_00ae33f8(g); t->k = true; }
// as ._Z10f_00b796a4P10T_00b796a4 00b796a4
