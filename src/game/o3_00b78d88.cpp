extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Tg_00b78d88 { virtual void v(); u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; inline void cp(const Tg_00b78d88& o) { b4 = o.b4; b5 = o.b5; h18 = o.h18; b20 = o.b20; w8 = o.w8; w12 = o.w12; b21 = o.b21; h16 = o.h16; } };
struct P3_00b78d88 { u32 z[30]; Tg_00b78d88* p; }; struct T_00b78d88 { u32 z[23]; P3_00b78d88* a; u32 z2[174]; Tg_00b78d88 x; };
void f_00b78d88(T_00b78d88* t, Tg_00b78d88* s) { if (s) { t->x = *s; t->a->p = &t->x; } else t->a->p = 0; }
// as ._Z10f_00b78d88P10T_00b78d88P11Tg_00b78d88 00b78d88
