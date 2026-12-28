#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_00144c8c_gm6268; struct unk_00144c8c_gm6268_0; 
struct unk_00144c8c_gm6268 { unk_00144c8c_gm6268_0* f_0; }; struct unk_00144c8c_gm6268_0 { char pad_0[128]; u32 f_80; }; struct unk_00144c8c_l { u32 f_0; }; extern unk_00144c8c_gm6268 g_00144c8c_0;
extern "C" {
int fn_000fde80(u32, int, int, int, void*, int, int);

extern "C" u8 fn_00144c8c(S* s) { unk_00144c8c_l l; int v0; u32 h_ = (u32)(g_00144c8c_0.f_0->f_80); if (int(FLD(u32, int(h_) + 851968, 4044)) != 0) { v0 = int(FLD(u32, int(h_) + 851968, 4044) + 21216); } else { v0 = 0; } l.f_0 = 0; return u8(fn_000fde80(u32(h_), 0, 4145, 4, &l, 2, FLD(u32, v0, 20932))); }
}
