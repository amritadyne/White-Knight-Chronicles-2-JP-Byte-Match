extern "C" void stub_any();
#include "wkc2.h"
struct Tx_00b78894 { u32 a[20]; u32 b[7]; u32 q[9]; u32 c; u32 z; inline void mk(u32 id) { u32 o = b[id]; b[id] = 0; q[o & c] = id; c += o & 1; } inline void st(u32 i, u32 v); inline void s6(u32 v); };
struct Q_00b78894 { u32 z; Tx_00b78894 t[8]; u32 b[8]; u32 q[9]; u32 c; inline void mk(u32 id) { u32 o = b[id]; b[id] = 0; q[o & c] = id; c += o & 1; } };
struct G_00b78894 { u32 i[35], j[35]; } __attribute__((aligned(256))); extern const G_00b78894 g __asm__("lbl_011be3c8");
struct D_00b78894 { char x[24]; Q_00b78894 p; };
inline void Tx_00b78894::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }
inline void Tx_00b78894::s6(u32 v) { a[19] = v; mk(6); }
void f_00b78894(void*, D_00b78894* d, u32 i, u32 j, u32 v) { Q_00b78894* p = &d->p; u32 k = g.j[j]; Tx_00b78894* x = &p->t[i]; x->a[j] = v; x->mk(k); p->mk(i); }
// as ._Z10f_00b78894PvP10D_00b78894jjj 00b78894
