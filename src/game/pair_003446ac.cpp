#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_003446ac_gm1b80; struct unk_003446ac_gm1b80_0; 
struct unk_003446ac_gm1b80 { unk_003446ac_gm1b80_0* f_0; }; struct unk_003446ac_gm1b80_0 { u32 f_0; char pad_4[156]; u32 f_a0; }; extern unk_003446ac_gm1b80 g_003446ac_0;
extern "C" {
int fn_002e37e0(u32); int fn_00246ba0(int, int); int fn_002e4174(u32, int); int fn_002e8090(u32, int); void* fn_002e4124(u32); int fn_00320a64(u32); void fn_002e829c(u32, int, int); int fn_00321d04(u32); void* fn_002919b8(u32, u32); void* fn_002e9830(u32);

extern "C" int fn_003446ac(S* s) { int t0; char* t4; int t5; int t7; char* t10; u32 v0; u32 v1; t0 = (int)(fn_002e37e0((u32)(u32(g_003446ac_0.f_0->f_0)))); if ((t0 & 0xff) == 0) { fn_00246ba0(1, 0); v0 = (u32)(u32(g_003446ac_0.f_0->f_0)); fn_002e4174((u32)(v0), 1); fn_002e8090((u32)(v0), 1); t4 = (char*)(fn_002e4124((u32)(v0))); t5 = (int)(fn_00320a64((u32)(t4))); if ((t5 & 0xff) != 0) { t7 = (int)(fn_00321d04((u32)(t4))); if ((t7 & 0xff) != 0) { v1 = (u32)(u32(g_003446ac_0.f_0->f_a0)); t10 = (char*)(fn_002919b8((u32)(v1), (u32)(fn_002e9830((u32)(v0))))); if (t10 != 0) { FLD(u8, t10, 57) = u8((FLD(u8, t10, 57)) & 0xfffffffe); } } } fn_002e829c((u32)(v0), 1, 1); } return 1; }
}
