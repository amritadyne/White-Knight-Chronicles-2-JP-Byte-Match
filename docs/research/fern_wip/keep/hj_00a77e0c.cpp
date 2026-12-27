#include "wkc2.h"
union Fv { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv nan_, inf_;
static inline int sg1(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv&)x).b.s; }
static inline int sg9(float x) { Fv v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv eps_;
static inline u16 ga_u16(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv*)x)->w[0] & 0x8000; }
extern "C" { short fn_00bcdce0(short*, double*); short fn_00bcdcf0(double*, int); } union Uw { double d; float f; u16 w[4]; }; static inline short un_(short* e, double* w) { return fn_00bcdce0(e, w); }
static inline void ld_(double* w, int n) { fn_00bcdcf0(w, n); }
extern const double nand_; extern const float nanf_;
double f(double x, double y) { double w; short yc, xc; short ex = fn_00a78f80(&x); short ey = fn_00a78f80(&y); if (ex < 0 && ey < 0) { short n, neg; if (y < 0.0) y = -y; if (x < 0.0) { x = -x; neg = 1; } else neg = 0; w = y; fn_00bcdce0(&yc, &w); w = x; for (n = 0; 0 <= n && fn_00bcdce0(&xc, &w) != 0 && 0 <= (n = xc - yc); w = x) for (; 0 <= n; --n) { w = y; fn_00bcdcf0(&w, n); if (w <= x) { x -= w; break; } }  double r = x; if (neg) r = -x; return r; } else if (ex == 2) return x; else if (ey == 2) return y; else if (ex == 1 || ey == 0) { fn_00a79240(0x20000000); return nand_; } else return x; }
// as ._Z1fdd 00a77e0c
