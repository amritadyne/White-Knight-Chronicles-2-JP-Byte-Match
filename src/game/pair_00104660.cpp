#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };  struct unk_00104660_gm69ac; struct unk_00104660_gm69ac_0; 
struct unk_00104660_gm69ac { unk_00104660_gm69ac_0* f_0; }; struct unk_00104660_gm69ac_0 { char pad_0[132]; void* f_84; }; extern unk_00104660_gm69ac g_00104660_0;
extern "C" {
int fn_0012785c(void*);

extern "C" int fn_00104660(S* s) { int t0;  u32 r_;  if ((FIELD(u32, s, 856012)) != 0) { if (int(g_00104660_0.f_0->f_84) != 0) { t0 = (int)(fn_0012785c((void*)(g_00104660_0.f_0->f_84))); if (t0 != 0) { if (t0 != 1) { { r_ = -1; goto out_; } } { r_ = 0; goto out_; } } { r_ = 1; goto out_; } } } r_ = 0; out_: return r_;  }
}
