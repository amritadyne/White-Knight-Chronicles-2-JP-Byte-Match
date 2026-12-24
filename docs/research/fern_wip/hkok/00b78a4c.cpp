extern "C" void stub_any();
#include "wkc2.h"
struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); };
static inline void w(Cx* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }
extern Cx* g __asm__("lbl_G"); struct T;
void f(T* t, u32 v) { w(g, 0x417cc, 0); w(g, 0x41800, 0x1000000 | ((v + 4) << 4)); }
// as ._Z1fP1Tj 00b78a4c
