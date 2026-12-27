#include "wkc2.h"
union Fv_00a792f0 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a792f0 nan_, inf_;
static inline int sg1(float x) { Fv_00a792f0 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a792f0 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a792f0&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a792f0&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a792f0&)x).b.s; }
static inline int sg9(float x) { Fv_00a792f0 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a792f0 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a792f0 eps_;
static inline u16 ga_u16(float x) { Fv_00a792f0 v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv_00a792f0*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv_00a792f0 v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv_00a792f0*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv_00a792f0 v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv_00a792f0*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv_00a792f0 v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv_00a792f0*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv_00a792f0 v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv_00a792f0*)x)->w[0] & 0x8000; }
extern "C" short fn_00bcdd10s(float*, int);
short f_00a792f0(float* p, float y, short e) { float x = p[0]; if (x < -229.0f || y == 0.0f) { p[0] = x < -229.0f ? 0.0f : y; return 0; } else if (229.0f < x) { p[0] = inf_.f; return 1; } else { float g; x *= 1.4426950216293335f; short xc = (short)(x + (x < 0.0f ? -0.5f : 0.5f)); g = xc; g = (float)((p[0] + g * -0.6931470632553101f) + g * -1.1730463711501216e-07f); if (-eps_.f < g && g < eps_.f) p[0] = y; else { const float z = g * g; const float w = 0.0999748557806015f * z; g *= z * 0.008320826105773449f + 0.5f; p[0] = ((double)w + g + 1.0) / ((double)w - g + 1.0) * y; } return fn_00bcdd10s(p, xc + e); } }
// as ._Z10f_00a792f0Pffs 00a792f0
