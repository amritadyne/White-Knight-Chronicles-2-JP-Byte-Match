#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Q { char p[16]; RefArr a; Q() __asm__("fn_00bc3810"); };
struct P { u32 a, b, c; P() { a = 0; } };
struct D_0008f1f4 { char p[52]; Ref<2> a, b; Q q0, q1, q2, q3; char z[360]; P e[8]; D_0008f1f4(); };
D_0008f1f4::D_0008f1f4() { }
