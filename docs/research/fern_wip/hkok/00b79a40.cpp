extern "C" void stub_any();
#include "wkc2.h"
struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); }; extern Cx* g __asm__("lbl_G");
static inline void w(Cx* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }
void f() { w(g, 0x417c8, 1); w(g, 0x417cc, 1); }
// as ._Z1fv 00b79a40
