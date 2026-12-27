#include "wkc2.h"
union Fv_00a78b30 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a78b30 nan_, inf_;
static inline int sg1(float x) { Fv_00a78b30 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a78b30 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a78b30&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a78b30&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a78b30&)x).b.s; }
static inline int sg9(float x) { Fv_00a78b30 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a78b30 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a78b30 eps_;
float f_00a78b30(float x) { short e; float y; switch (fn_00bcdd00(&e, &x)) { case 1: if (!sg2(x)) return x; break; case 2: case 0: return x; } if (sg2(x)) { fn_00a79240(0x20000000); return nan_.f; } if (e & 1) { x += x; --e; } y = (-0.09977000206708908f * x + 0.710349977016449f) * x + 0.38659998774528503f; y = y + x / y; y = 0.25f * y + x / y; fn_00bcdd10(&y, e / 2); return y; }
// as ._Z10f_00a78b30f 00a78b30
