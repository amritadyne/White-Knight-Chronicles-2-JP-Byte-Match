#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_005eec78_g2344; struct unk_005eec78_g2344_0; struct unk_005eec78_g2344_0_6c; struct unk_005eec78_g2344_0_6c_8; struct S { char z0[5120]; u32 a5120; u8 a5124; u8 a5125; bool a5126; };
struct unk_005eec78_g2344 { unk_005eec78_g2344_0* f_0; }; struct unk_005eec78_g2344_0 { char pad_0[108]; unk_005eec78_g2344_0_6c* f_6c; }; struct unk_005eec78_g2344_0_6c { char pad_0[8]; unk_005eec78_g2344_0_6c_8* f_8; }; struct unk_005eec78_g2344_0_6c_8 { char pad_0[272]; u32 f_110; }; extern unk_005eec78_g2344 g_005eec78_0;
extern "C" {
int fn_00bc7b40(u32, u8, u8); void* fn_003fd62c(u32, u16, int, int);

extern "C" void fn_005eec78(S* s) { int t1; if (s->a5126 == 0) { return; } t1 = (int)(fn_00bc7b40((u32)(fn_003fd62c((u32)(u32(g_005eec78_0.f_0->f_6c->f_8->f_110)), u16(FIELD(u16, s, 5122)), 0, 0)), u8(s->a5124), u8(s->a5125))); if ((t1 & 0xff) == 0) return; s->a5126 = 0; s->a5120 = 0; s->a5124 = 0; s->a5125 = 0; }
}
