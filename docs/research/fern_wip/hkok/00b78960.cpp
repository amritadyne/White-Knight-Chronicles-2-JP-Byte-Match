extern "C" void stub_any();
#include "wkc2.h"
struct Tx { u32 a[20]; u32 b[7]; u32 q[9]; u32 c; u32 z; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } inline void st(u32 i, u32 v); inline void s6(u32 v); };
struct Q { u32 z; Tx t[8]; u32 b[8]; u32 q[9]; u32 c; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } };
struct G { u32 i[35], j[35]; }; extern const G g __asm__("lbl_011be3c8");
static inline u32 lk(const u32* t, u32 i) { return t[i]; }
struct D { char x[24]; Q p; };
inline void Tx::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }
inline void Tx::s6(u32 v) { a[19] = v; mk(6); }
void f(void*, D* d, u32 i, u32 v) { Q* p = &d->p; p->t[i].s6(v); p->mk(i); }
// as ._Z1fPvP1Djj 00b78960
