#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_005c6218(void*); struct M1 { char p[8548]; ~M1() { fn_005c6218(this); } };extern "C" void fn_005c52dc(void*); struct M2 { char p[8]; ~M2() { fn_005c52dc(this); } };
extern "C" { static void __attribute__((noinline)) stub_00567444(u32 p) { stub_any(); } }
struct Em { int a[2]; ~Em() {} }; struct D_00567624 { virtual ~D_00567624(); Em g0; void* f12; void* f16; void* f20; void* f24; void* f28; void* f32; char g1[1028]; void (*fr)(void*); char g2[126624]; void* fa; void* fb; int g3; M1 a; M2 b; void del(void*& p) { if (p) { fr(p); p = 0; } } };
D_00567624::~D_00567624() { if (f24) { fr(f24); f24 = 0; } if (f28) { fr(f28); f28 = 0; } if (f12) { fr(f12); f12 = 0; } if (f16) { fr(f16); f16 = 0; } if (f20) { fr(f20); f20 = 0; } if (f32) { fr(f32); f32 = 0; } if (fb) { fr(fb); fb = 0; } stub_00567444((u32)fa); if (fa) { fr(fa); fa = 0; } }


