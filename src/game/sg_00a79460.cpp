#include "wkc2.h"
union Fv_00a79460 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a79460 nan_, inf_;
static inline int sg1(float x) { Fv_00a79460 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a79460 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a79460&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a79460&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a79460&)x).b.s; }
static inline int sg9(float x) { Fv_00a79460 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a79460 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a79460 eps_;
static inline u16 ga_u16(float x) { Fv_00a79460 v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv_00a79460*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv_00a79460 v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv_00a79460*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv_00a79460 v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv_00a79460*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv_00a79460 v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv_00a79460*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv_00a79460 v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv_00a79460*)x)->w[0] & 0x8000; }
extern "C" float fn_00a78040(float, float);
float f_00a79460(float x, int n) { short xc; switch (fn_00bcdd00(&xc, &x)) { case 2: return x; case 0: fn_00a79240(0x4000000); return -inf_.f; case 1: if (!sg2(x)) return x; default: if (sg2(x)) { fn_00a79240(0x20000000); return nan_.f; } if (x < 0.7071067690849304f) { x += x; --xc; }float y = x - 1.0f; float t = y / (x + 1.0f); float z = t * t; z = y - z * ((z * 0.29884400963783264f + 0.3997655212879181f) * z + 0.6666679382324219f); float w = t * z; float e = xc;if (n == 0) return e * 0.6931470632553101f + (y - (e * -1.1730463711501216e-07f + w));if (0 < n) return e * 0.30102992057800293f + (y * 0.4342944622039795f + (y * 1.9699271547324315e-08f - (w * 0.4342944920063019f + e * -7.508597832384112e-08f)));return e + (y * 1.4426950216293335f + (y * 1.925963033500011e-08f + w * -1.4426950216293335f)); } }
// as ._Z10f_00a79460fi 00a79460
