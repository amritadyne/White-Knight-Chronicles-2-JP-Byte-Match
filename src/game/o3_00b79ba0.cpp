extern "C" void stub_any();
#include "wkc2.h"
struct P_00b79ba0 { u32 a[35]; u32 b[28]; u32 q[30]; u32 c; inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; } inline void st(u32 i, u32 v); };
struct G_00b79ba0 { u32 i[35], j[35]; }; extern const G_00b79ba0 g __asm__("lbl_011be3c8");
struct D_00b79ba0 { char x[24]; P_00b79ba0 p; }; struct T_00b79ba0 { char x[100]; D_00b79ba0* d; };
inline void P_00b79ba0::st(u32 i, u32 v) { a[i] = v; mk(g.i[i]); }
static inline u32 fb(float f) { union { float f; u32 u; } x; x.f = f; return x.u; }
void f_00b79ba0(T_00b79ba0* t, u32 i, float v) { t->d->p.st(i, fb(v)); }
// as ._Z10f_00b79ba0P10T_00b79ba0jf 00b79ba0
