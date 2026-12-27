// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
typedef __vector unsigned int VU; struct hkV_00c89a20 { V4 q; void load(const float* p) { q = vec_ld(0, p); } void store(float* p) const { *(V4*)p = q; } void stm(float* p, V4 b, VU m) const { vec_st(vec_sel(q, b, m), 0, p); } void eq(V4 v) { q = v; } void operator=(const hkV_00c89a20& o) { q = o.q; } void sel(const hkV_00c89a20& a, V4 b, VU m) { q = vec_sel(a.q, b, m); } }; struct Tr_00c89a20 { hkV_00c89a20 c[4]; hkV_00c89a20& col(int i) { return c[i]; } const hkV_00c89a20& col(int i) const { return c[i]; } void get(float* f) const; void set(const float* f); };
static inline hkV_00c89a20& cv(float* f) { return *(hkV_00c89a20*)f; } static inline const hkV_00c89a20& cv(const float* f) { return *(const hkV_00c89a20*)f; }
#define KM const VU m = (VU){0, 0, 0, 0xffffffff};
#define KZ const V4 z = (V4){0, 0, 0, 0};
#define K1 const V4 o = (V4){1, 1, 1, 1};
void Tr_00c89a20::get(float* f) const { KZ K1 KM const float* g = (const float*)c; hkV_00c89a20 a; a.load(g); a.stm(f, z, m); a.load(g + 4); a.stm(f + 4, z, m); a.load(g + 8); a.stm(f + 8, z, m); a.load(g + 12); a.stm(f + 12, o, m); }
// as ._ZNK11Tr_00c89a203getEPf 00c89a20
