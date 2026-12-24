extern "C" void stub_any();
#include "wkc2.h"
struct Tx_00b7a418 { u32 a[20]; u32 b[7]; u32 q[9]; u32 c; u32 z; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } inline void st(u32 i, u32 v); inline void s6(u32 v); };
struct Q_00b7a418 { u32 z; Tx_00b7a418 t[8]; u32 b[8]; u32 q[9]; u32 c; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } };
struct G_00b7a418 { u32 i[35], j[35]; } __attribute__((aligned(256))); extern const G_00b7a418 g __asm__("lbl_011be3c8");
struct G2_00b7a418 { u32 x[35]; u32 v; };
static inline u32 lz(const u32* t) { return t[35]; }
struct D_00b7a418 { char x[24]; Q_00b7a418 p; };
inline void Tx_00b7a418::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }
inline void Tx_00b7a418::s6(u32 v) { a[19] = v; mk(6); }
struct T_00b7a418 { char x[96]; D_00b7a418* d; };
void f_00b7a418(T_00b7a418* t, u32 i, u32 j, u32 v) { Q_00b7a418* p = &t->d->p; p->t[i].st(j, v); p->mk(i); }
// as ._Z10f_00b7a418P10T_00b7a418jjj 00b7a418
