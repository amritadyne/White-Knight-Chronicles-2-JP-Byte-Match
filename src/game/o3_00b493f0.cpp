extern "C" void stub_any();
#include "wkc2.h"
struct Out_00b493f0 { u32 t; u32 a, b, c; u8 d, e; int g; };
static inline u32 h(u32 x) { switch (x) { case 0: return 6; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 6: return 6; case 7: return 7; } return 6; }
struct I_00b493f0 { u32 k; int a, b; };
void f_00b493f0(I_00b493f0* i, Out_00b493f0* o) { o->t = h(i->k); o->b = i->b; o->a = i->a; o->c = 0; o->g = 0; o->d = 0; o->e = 0; }
// as ._Z10f_00b493f0P10I_00b493f0P12Out_00b493f0 00b493f0
