#include "wkc2.h"
struct Cb_0005355c { Cb_0005355c() {} virtual void k(); };
struct V3_0005355c { u16 x, y, z; V3_0005355c() {} void s(int a, int b, int c) { __builtin_memset(this, 0, sizeof(*this)); } }; struct I_0005355c { V3_0005355c a; V3_0005355c b; u32 c, d; u8 e; bool f; u16 g; I_0005355c() { e = 14; d = 0; c = 0; f = 1; g = 0; b.s(0, 0, 0); a.s(0, 0, 0); } };
struct D_0005355c : Cb_0005355c { u32 a; u32 z; I_0005355c i; u32 z1; I_0005355c j; u32 b[2]; bool c; u32 d; D_0005355c(); };
D_0005355c::D_0005355c() : a(0) { c = 0; d = 0; }
