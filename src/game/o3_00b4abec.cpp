extern "C" void stub_any();
#include "wkc2.h"
struct T_00b4abec { int x[7]; u32 a; int y[4]; u32 b; };
static inline u32 g(u32 k) { switch (k) { case 0: return 1; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 6: return 6; case 7: return 7; } return 1; }
void f_00b4abec(T_00b4abec* t, u32 k) { t->a = k; t->b = g(k); }
// as ._Z10f_00b4abecP10T_00b4abecj 00b4abec
