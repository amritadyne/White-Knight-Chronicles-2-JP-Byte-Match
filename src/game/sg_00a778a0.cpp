#include "wkc2.h"
union Fv_00a778a0 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a778a0 nan_, inf_;
static inline int sg1(float x) { Fv_00a778a0 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a778a0 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a778a0&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a778a0&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a778a0&)x).b.s; }
static inline int sg9(float x) { Fv_00a778a0 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a778a0 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a778a0 eps_;
static inline u16 ga_u16(float x) { Fv_00a778a0 v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv_00a778a0*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv_00a778a0 v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv_00a778a0*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv_00a778a0 v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv_00a778a0*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv_00a778a0 v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv_00a778a0*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv_00a778a0 v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv_00a778a0*)x)->w[0] & 0x8000; }
float f_00a778a0(float y, float x) { u16 i; float z; short ex = fn_00a791d4(&x); short ey = fn_00a791d4(&y); if (ex <= 0 && ey <= 0) { i = 0; if (sg2(y)) { y = -y; i = 8; } if (sg2(x)) { x = -x; i ^= 6; } if (x < y) { i ^= 2; z = x / y; } else z = ex == 0 ? 0.0f : y / x; } else if (ey == 2) return y; else if (ex == 2) return x; else { z = ex == ey ? 1.0f : 0.0f; i = ga_u16(y) ? 8 : 0; i = ga_u16(x) ? i | 6 : i; if (ey == 1) i ^= 2; } return fn_00a79020(z, i); }
// as ._Z10f_00a778a0ff 00a778a0
