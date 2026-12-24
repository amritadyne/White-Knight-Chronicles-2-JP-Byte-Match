extern "C" void stub_any();
#include "wkc2.h"
struct P { u32 a[35]; u32 b[28]; u32 q[30]; u32 c; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } inline void st(u32 i, u32 v); };
struct G { u32 i[35], j[35]; }; extern const G g __asm__("lbl_011be3c8");
struct D { char x[24]; P p; }; struct T { char x[100]; D* d; };
inline void P::st(u32 i, u32 v) { a[i] = v; mk(g.i[i]); }
static inline u32 fb(float f) { return *(u32*)&f; }
void f(void*, D* d, u32 i, float v) { d->p.st(i, fb(v)); }
// as ._Z1fPvP1Djf 00b79c78
