extern "C" void stub_any();
#include "wkc2.h"
struct Cx_00b79a40 { u32 *b, *e, *c; int (*cb)(Cx_00b79a40*, u32); }; extern Cx_00b79a40* g __asm__("lbl_G");
static inline void w(Cx_00b79a40* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }
void f_00b79a40() { w(g, 0x417c8, 1); w(g, 0x417cc, 1); }
// as ._Z10f_00b79a40v 00b79a40
