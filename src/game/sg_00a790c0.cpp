#include "wkc2.h"
union Fv_00a790c0 { u16 w[2]; float f; u32 u; struct { u16 s : 1, r : 15; } b; };
extern "C" { float fn_00a79240(int); float fn_00a79020(float, u16); short fn_00a791d4(float*); short fn_00a792f0(float*, float, short); }
extern Fv_00a790c0 nan_, inf_;
static inline int sg1(float x) { Fv_00a790c0 v; v.f = x; return v.w[0] & 0x8000; }
static inline int sg2(float x) { Fv_00a790c0 v; v.f = x; return (v.u >> 16) & 0x8000; }
static inline int sg3(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool sg4(const float& x) { return (((const u16*)&x)[0] & 0x8000) != 0; }
static inline int sg5(const float* x) { return ((const u16*)x)[0] & 0x8000; }
static inline int sg6(const float& x) { return ((const Fv_00a790c0&)x).w[0] & 0x8000; }
static inline int sg7(const float& x) { return ((const Fv_00a790c0&)x).w[0] >> 15; }
static inline int sg8(const float& x) { return ((const Fv_00a790c0&)x).b.s; }
static inline int sg9(float x) { Fv_00a790c0 v; v.f = x; return v.u & 0x80000000; }
static inline int sga(float x) { Fv_00a790c0 v; v.f = x; return v.b.s; }
static inline int sgb(float x) { u32 u = *(u32*)&x; return (u >> 16) & 0x8000; }
extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv_00a790c0 eps_;
static inline u16 ga_u16(float x) { Fv_00a790c0 v; v.f = x; return v.w[0] & 0x8000; }
static inline u16 gb_u16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u16 gc_u16(const float* x) { return ((const Fv_00a790c0*)x)->w[0] & 0x8000; }
static inline s16 ga_s16(float x) { Fv_00a790c0 v; v.f = x; return v.w[0] & 0x8000; }
static inline s16 gb_s16(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline s16 gc_s16(const float* x) { return ((const Fv_00a790c0*)x)->w[0] & 0x8000; }
static inline int ga_int(float x) { Fv_00a790c0 v; v.f = x; return v.w[0] & 0x8000; }
static inline int gb_int(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline int gc_int(const float* x) { return ((const Fv_00a790c0*)x)->w[0] & 0x8000; }
static inline bool ga_bool(float x) { Fv_00a790c0 v; v.f = x; return v.w[0] & 0x8000; }
static inline bool gb_bool(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline bool gc_bool(const float* x) { return ((const Fv_00a790c0*)x)->w[0] & 0x8000; }
static inline u32 ga_u32(float x) { Fv_00a790c0 v; v.f = x; return v.w[0] & 0x8000; }
static inline u32 gb_u32(const float& x) { return ((const u16*)&x)[0] & 0x8000; }
static inline u32 gc_u32(const float* x) { return ((const Fv_00a790c0*)x)->w[0] & 0x8000; }
static const u16 mk_[16] = { 0x0, 0x1, 0x3, 0x7, 0xf, 0x1f, 0x3f, 0x7f, 0xff, 0x1ff, 0x3ff, 0x7ff, 0xfff, 0x1fff, 0x3fff, 0x7fff };
static const u32 sb_[2] = { 1, 0 };
short f_00a790c0(float* px, short n) { u16* p = (u16*)px; u16 f1; short e = (p[0] & 0x7f80) >> 7; if (e == 255) { if ((p[0] & 0x7f) == 0 && p[1] == 0) return 1;  return 2; }  { if ((p[0] & ~0x8000) != 0 || p[1] != 0) { e = -e - n + 150; if (e <= 0) return 0;  if (23 < e) { p[0] &= 0x8000; p[1] = 0; return -1; }  { f1 = mk_[e & 15]; e >>= 4; u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1; if (0 < e) { f1 |= p[1]; p[1] = 0; } return (f1 != 0 ? -1 : 0); } }  return 0; } }
// as ._Z10f_00a790c0Pfs 00a790c0
