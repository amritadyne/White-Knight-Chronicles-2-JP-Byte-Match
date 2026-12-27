#include "wkc2.h"
union Fv_00a77688 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a77688 nan_, inf_;
static inline int sg1(float x) { Fv_00a77688 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a77688 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a77688&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a77688&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a77688&)x).b.s; }
static inline int sg9(float x) { Fv_00a77688 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a77688 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a77688 eps_;
static inline u16 ga_u16(float x) { Fv_00a77688 v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv_00a77688*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv_00a77688 v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv_00a77688*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv_00a77688 v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv_00a77688*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv_00a77688 v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv_00a77688*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv_00a77688 v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv_00a77688*)x)->w[0] & 0x8000; }
static inline float rt(float x) { float r; __asm__ ("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }
float f_00a77688(float x) { u32 i; if (x != x) return x; if (x < 0.0f) { x = -x; i = 4; } else i = 2; if (x <= 0.7071067690849304f) x = fn_00a79020(x / rt((1.0f - x) * (1.0f + x)), i & 6); else if (x <= 1.0f) x = fn_00a79020(rt((1.0f - x) * x + (1.0f - x)) / x, (i ^ 2) & 6); else { fn_00a79240(0x20000000); x = nan_.f; } return x; }
// as ._Z10f_00a77688f 00a77688
