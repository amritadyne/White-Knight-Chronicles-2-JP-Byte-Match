#include "wkc2.h"
union Fv_00a77a18 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a77a18 nan_, inf_;
static inline int sg1(float x) { Fv_00a77a18 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a77a18 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a77a18&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a77a18&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a77a18&)x).b.s; }
static inline int sg9(float x) { Fv_00a77a18 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a77a18 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
float f_00a77a18(float x) { switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: return sg1(x) ? -1.5707963705062866f : 1.5707963705062866f; default: { u16 i = 0; if (x < 0.0f) { x = -x; i = 8; } if (1.0f < x) { x = 1.0f / x; i ^= 2; } return fn_00a79020(x, i); } } }
// as ._Z10f_00a77a18f 00a77a18
