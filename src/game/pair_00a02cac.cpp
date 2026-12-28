#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_00a02cac_gm2da0; 
struct unk_00a02cac_gm2da0 { bool f_0; char pad_1[3]; u32 f_4; }; struct unk_00a02cac_l { u32 f_0; }; extern unk_00a02cac_gm2da0 g_00a02cac_0; extern char g_00a02cac_1[]; extern char g_00a02cac_2[];
extern "C" {
void* fn_009c0250(S*); int fn_009c01d4(S*); int fn_009c5218(S*, int, void*); void fn_00a09d14(S*);

extern "C" int fn_00a02cac(S* s) { char* t0; int t1; int t2; unk_00a02cac_l l; u8 v0; if (int(g_00a02cac_0.f_0) == 0) { g_00a02cac_0.f_4 = u32(g_00a02cac_0.f_4 + 1); if (int(g_00a02cac_0.f_4) > 99) { return 0; } v0 = (u8)(u8(g_00a02cac_0.f_0)); t0 = (char*)(fn_009c0250(s)); if (t0 == 0) { return 0; } l.f_0 = v0; t1 = (int)(fn_009c01d4(s)); if (t1 <= 0) { return 0; } t2 = (int)(fn_009c5218(s, 2, (void*)(&l))); if (t2 >= 0) { ((void (*)(void*, void*, u32))t0)(s, g_00a02cac_1, l.f_0); } else { ((void (*)(void*, void*))t0)(s, g_00a02cac_2); } fn_00a09d14(s); return 0; } return 0; }
}
