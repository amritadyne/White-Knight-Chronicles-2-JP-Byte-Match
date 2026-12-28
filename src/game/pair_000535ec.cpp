#include "wkc2.h"
struct Cb_000535ec { Cb_000535ec() {} virtual void k(); };
struct V3_000535ec { u16 x, y, z; V3_000535ec() {} void s(int a, int b, int c) { __builtin_memset(this, 0, sizeof(*this)); } }; struct I_000535ec { V3_000535ec a; V3_000535ec b; u32 c, d; u8 e; bool f; u16 g; I_000535ec() { e = 14; d = 0; c = 0; f = 1; g = 0; b.s(0, 0, 0); a.s(0, 0, 0); } };
struct D_000535ec : Cb_000535ec { u32 a; u32 z; I_000535ec i; u32 z1; I_000535ec j; u32 b[2]; bool c; u32 d; D_000535ec(); };
D_000535ec::D_000535ec() : a(0) { c = 0; d = 0; }
