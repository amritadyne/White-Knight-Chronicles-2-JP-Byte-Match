extern "C" void stub_any();
#include "wkc2.h"
struct Cx_00b78a4c { u32 *b, *e, *c; int (*cb)(Cx_00b78a4c*, u32); };
static inline void w(Cx_00b78a4c* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }
extern Cx_00b78a4c* g __asm__("lbl_G"); struct T_00b78a4c;
void f_00b78a4c(T_00b78a4c* t, u32 v) { w(g, 0x417cc, 0); w(g, 0x41800, 0x1000000 | ((v + 4) << 4)); }
// as ._Z10f_00b78a4cP10T_00b78a4cj 00b78a4c
