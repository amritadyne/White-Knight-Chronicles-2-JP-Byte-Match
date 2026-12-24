extern "C" void stub_any();
#include "wkc2.h"
struct Tx_00b78960 { u32 a[20]; u32 b[7]; u32 q[9]; u32 c; u32 z; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } inline void st(u32 i, u32 v); inline void s6(u32 v); };
struct Q_00b78960 { u32 z; Tx_00b78960 t[8]; u32 b[8]; u32 q[9]; u32 c; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } };
struct G_00b78960 { u32 i[35], j[35]; }; extern const G_00b78960 g __asm__("lbl_011be3c8");
static inline u32 lk(const u32* t, u32 i) { return t[i]; }
struct D_00b78960 { char x[24]; Q_00b78960 p; };
inline void Tx_00b78960::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }
inline void Tx_00b78960::s6(u32 v) { a[19] = v; mk(6); }
void f_00b78960(void*, D_00b78960* d, u32 i, u32 v) { Q_00b78960* p = &d->p; p->t[i].s6(v); p->mk(i); }
// as ._Z10f_00b78960PvP10D_00b78960jj 00b78960
