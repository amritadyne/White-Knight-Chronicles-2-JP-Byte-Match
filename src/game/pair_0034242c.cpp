#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_0034242c_gm1b80; struct unk_0034242c_gm1b80_0; struct unk_0034242c_gm1b80_0_84; 
struct unk_0034242c_gm1b80 { unk_0034242c_gm1b80_0* f_0; }; struct unk_0034242c_gm1b80_0 { u32 f_0; u32 f_4; char pad_8[124]; unk_0034242c_gm1b80_0_84* f_84; }; struct unk_0034242c_gm1b80_0_84 { char pad_0[3336]; float f_d08; }; extern unk_0034242c_gm1b80 g_0034242c_0;
extern "C" {
void* fn_0003f9e4(S*); void* fn_00527454(void*, u32); void* fn_001684d8(u32, u32); void* fn_002e9830(u32); void fn_0003fab4(void*, int);

extern "C" int fn_0034242c(S* s) { char* t0; char* t1; char* t3; float v0; u32 v1;  int r_;  t0 = (char*)(fn_0003f9e4(s)); if (int(g_0034242c_0.f_0->f_84) != 0) { v0 = float(g_0034242c_0.f_0->f_84->f_d08); t1 = (char*)(fn_00527454((void*)(g_0034242c_0.f_0->f_84), (u32)(t0))); if (t1 != 0) { v1 = (u32)(u32(g_0034242c_0.f_0->f_4)); t3 = (char*)(fn_001684d8((u32)(((v1))), (u32)(fn_002e9830((u32)(u32(g_0034242c_0.f_0->f_0)))))); if (t3 != 0) { if (v0 * v0 <= (vec_extract(FLD(vec, t3, 208), 0) - FIELD(float, t1, 16)) * (vec_extract(FLD(vec, t3, 208), 0) - FIELD(float, t1, 16)) + ((vec_extract(FLD(vec, t3, 208), 2) - FIELD(float, t1, 24)) * (vec_extract(FLD(vec, t3, 208), 2) - FIELD(float, t1, 24)))) { { r_ = (int)(4); goto out_; } } { r_ = (int)(0); goto out_; } } return 0; } else { return 0; } } r_ = (int)(0); out_: fn_0003fab4((void*)((char*)s + 8), (int)r_); return 1;  }
}
