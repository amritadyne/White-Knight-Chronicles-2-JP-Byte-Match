#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_007e94cc_g735c; struct unk_007e94cc_g738c; 
struct unk_007e94cc_g735c { char pad_0[144]; u16 f_90; u16 f_92; void* f_94; }; struct unk_007e94cc_g738c { char pad_0[12]; u32 f_c; }; struct unk_007e94cc_l { u64 f_0; u32 f_8; }; extern unk_007e94cc_g735c g_007e94cc_0; extern unk_007e94cc_g738c g_007e94cc_1;
extern "C" {
int fn_00041b4c(S*); void* fn_0002b9a0(K, u32, int); void* fn_00bc2f30(u32, int, u32);

extern "C" int fn_007e94cc(S* s) { char* t2; g_007e94cc_0.f_90 = 0; g_007e94cc_0.f_92 = fn_00041b4c(s); t2 = (char*)(fn_0002b9a0(K((int)(int(g_007e94cc_1.f_c))), (u32)(u32(u32(int(u32(g_007e94cc_0.f_92) << 3) + int(u32(g_007e94cc_0.f_92) << 5)) & 0x3ffff8)), 0)); g_007e94cc_0.f_94 = t2; fn_00bc2f30((u32)(t2), 0, (u32)(int(u32(g_007e94cc_0.f_92) << 3) + int(u32(g_007e94cc_0.f_92) << 5))); return 0; }
}
