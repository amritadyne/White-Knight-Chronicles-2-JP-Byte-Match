#include "wkc2.h"
union Fv_00a78c70 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a78c70 nan_, inf_;
static inline int sg1(float x) { Fv_00a78c70 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a78c70 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a78c70&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a78c70&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a78c70&)x).b.s; }
static inline int sg9(float x) { Fv_00a78c70 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a78c70 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a78c70 eps_;
static inline u16 ga_u16(float x) { Fv_00a78c70 v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv_00a78c70*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv_00a78c70 v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv_00a78c70*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv_00a78c70 v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv_00a78c70*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv_00a78c70 v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv_00a78c70*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv_00a78c70 v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv_00a78c70*)x)->w[0] & 0x8000; }
extern "C" float fn_00a78040(float, float);
float f_00a78c70(float x) { float g; switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: fn_00a79240(0x20000000); return nan_.f; default: if (x < -40.7 || 40.7 < x) x = fn_00a78040(x, 6.2831854820251465f); g = x * 0.6366197466850281f; long q = (int)(0.0f < g ? g + 0.5f : g - 0.5f); g = (x + (float)q * -1.570796251296997f) + (float)q * -7.549790126404332e-08f; if (-eps_.f < g && g < eps_.f) return q & 1 ? -1.0f / g : g; float z = g * g; float w = (z * 0.009709936566650867f - 0.4291161894798279f) * z + 1.0f; g = g * z * -0.09578230232000351f + g; return q & 1 ? -w / g : g / w; } }
// as ._Z10f_00a78c70f 00a78c70
