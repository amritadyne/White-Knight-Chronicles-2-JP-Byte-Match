extern "C" void stub_any();
#include "wkc2.h"
struct Tx { u32 a[20]; u32 b[7]; u32 q[9]; u32 c; u32 z; inline void mk(u32 id) { u32 o = b[id]; b[id] = 0; q[o & c] = id; c += o & 1; } inline void st(u32 i, u32 v); inline void s6(u32 v); };
struct Q { u32 z; Tx t[8]; u32 b[8]; u32 q[9]; u32 c; inline void mk(u32 id) { u32 o = b[id]; b[id] = 0; q[o & c] = id; c += o & 1; } };
struct G { u32 i[35], j[35]; } __attribute__((aligned(256))); extern const G g __asm__("lbl_011be3c8");
struct D { char x[24]; Q p; };
inline void Tx::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }
inline void Tx::s6(u32 v) { a[19] = v; mk(6); }
void f(void*, D* d, u32 i, u32 j, u32 v) { Q* p = &d->p; u32 k = g.j[j]; Tx* x = &p->t[i]; x->a[j] = v; x->mk(k); p->mk(i); }
// as ._Z1fPvP1Djjj 00b78894
