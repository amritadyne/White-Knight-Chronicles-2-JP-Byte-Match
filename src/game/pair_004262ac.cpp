#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_004262ac_gmc4c; struct unk_004262ac_a0_0; struct S { unk_004262ac_a0_0* a0; };
struct unk_004262ac_gmc4c { char pad_0[52]; u8 f_34; }; struct unk_004262ac_a0_0 { char pad_0[8]; u32 f_8; }; struct unk_004262ac_l { u32 f_0; }; unk_004262ac_gmc4c g_004262ac_0;
extern "C" {
int fn_00431614(void*); int fn_00431834(void*); int fn_00431c98(void*);

extern "C" int fn_004262ac(S* s, int a1) { int t0; int t1; int t2; unk_004262ac_l l; char* v2; l.f_0 = s->a0->f_8 + (a1 * 24); t0 = (int)(fn_00431614((void*)(&l))); if ((t0 & 0xff) != 0) { return 0; } t1 = (int)(fn_00431834((void*)(&l))); t2 = (int)(fn_00431c98((void*)(&l))); if ((t2 & 0xff) == 10) { return 0; } if ((t2 & 0xff) == 1) { return 0; } if ((t2 & 0xff) == 15) { return 0; } if ((t1 ^ 0x874f0000) == 26364) { return 0; } v2 = (char*)(&g_004262ac_0.f_34); while (FIELD(u32, v2, 0) != 0) { if (t1 == ({ int y_ = FIELD(u32, v2, 0); y_; })) { return 0; } v2 = (char*)((char*)v2 + 4); } return 1; }
}
