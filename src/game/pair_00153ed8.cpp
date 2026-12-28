#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)

extern "C" { void fn_0012ad10(void*, void*); void fn_0012b62c(void*, int); static void* __attribute__((noinline)) stub_001527c4(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } int fn_00bc2f30(void*, int, int); struct unk_00153ed8_gm6184; struct unk_00153ed8_gm6184_0; struct unk_00153ed8_gm6184 { unk_00153ed8_gm6184_0* f_0; }; struct unk_00153ed8_gm6184_0 { char pad_0[132]; u32 f_84; }; struct unk_00153ed8_a0 { char pad_0[36]; u32 f_24; }; extern unk_00153ed8_gm6184 g_00153ed8_0;
extern "C" void fn_00153ed8(unk_00153ed8_a0* a0, u32 a1) { void* t0; int t2; int t5; int v0; void* v1; if ((int)(a1) == (int)(0)) { return; } t0 = stub_001527c4((void*)(a0), (int)((int)a1)); if ((int)(t0) == (int)(0)) { return; } v0 = (int)((int)FLD(u32, t0, 60)); v1 = (void*)((&g_00153ed8_0)->f_0->f_84); if ((int)(FLD(u32, t0, 60)) != (int)(0)) { fn_0012b62c((void*)(v1), (int)(v0)); } fn_0012ad10((void*)(v1), (void*)((char*)t0 + 20)); t2 = fn_00bc2f30((void*)(t0), (int)(0), (int)(84)); a0->f_24 = (u32)((u32)(a0->f_24) | 0x80000000); return; } }
