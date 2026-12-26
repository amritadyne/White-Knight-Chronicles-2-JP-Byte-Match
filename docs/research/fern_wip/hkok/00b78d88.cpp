extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Tg { virtual void v(); u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; inline void cp(const Tg& o) { b4 = o.b4; b5 = o.b5; h18 = o.h18; b20 = o.b20; w8 = o.w8; w12 = o.w12; b21 = o.b21; h16 = o.h16; } };
struct P3 { u32 z[30]; Tg* p; }; struct T { u32 z[23]; P3* a; u32 z2[174]; Tg x; };
void f(T* t, Tg* s) { if (s) { t->x = *s; t->a->p = &t->x; } else t->a->p = 0; }
// as ._Z1fP1TP2Tg 00b78d88
