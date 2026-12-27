#include "wkc2_ref.h"

extern "C" void fn_00046278(void*);
struct Bs_0062a9f4 { virtual ~Bs_0062a9f4() {} };
struct D_0062a9f4 : Bs_0062a9f4 { char p[32]; int a; char q[160]; u32 b : 4, c : 1, d : 11; u16 e; u16 f, g; D_0062a9f4(); virtual ~D_0062a9f4(); };
D_0062a9f4::D_0062a9f4() { a = 0; f = 0; e = 0; g = 0; c = 0; fn_00046278(q); }
// as ._ZN10D_0062a9f4C1Ev 0062a9f4
