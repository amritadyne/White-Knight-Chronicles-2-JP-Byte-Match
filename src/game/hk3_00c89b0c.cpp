// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
typedef __vector unsigned int VU; struct hkV_00c89b0c { V4 q; void load(const float* p) { q = vec_ld(0, p); } void store(float* p) const { *(V4*)p = q; } void stm(float* p, V4 b, VU m) const { vec_st(vec_sel(vec_ld(0, (const float*)this), b, m), 0, p); } void eq(V4 v) { q = v; } void operator=(const hkV_00c89b0c& o) { q = o.q; } void sel(const hkV_00c89b0c& a, V4 b, VU m) { q = vec_sel(a.q, b, m); } }; struct Tr_00c89b0c { hkV_00c89b0c c[4]; hkV_00c89b0c& col(int i) { return (&c[0])[i]; } const hkV_00c89b0c& col(int i) const { return (&c[0])[i]; } void get(float* f) const; void set(const float* f); };
static inline hkV_00c89b0c& cv(float* f) { return *(hkV_00c89b0c*)f; } static inline const hkV_00c89b0c& cv(const float* f) { return *(const hkV_00c89b0c*)f; }
#define KM const VU m = (VU){0, 0, 0, 0xffffffff};
#define KZ const V4 z = (V4){0, 0, 0, 0};
#define K1 const V4 o = (V4){1, 1, 1, 1};
void Tr_00c89b0c::set(const float* f) { KZ KM K1 cv(f).stm((float*)&c[0], z, m); cv(f + 4).stm((float*)&c[1], z, m); cv(f + 8).stm((float*)&c[2], z, m); cv(f + 12).stm((float*)&c[3], o, m); }
// as ._ZN11Tr_00c89b0c3setEPKf 00c89b0c
