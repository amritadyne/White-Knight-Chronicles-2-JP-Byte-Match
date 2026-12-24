extern "C" void stub_any();
#include "wkc2.h"
struct T { int x[3]; u16 a; int y[3]; u32 b; };
static inline u32 g(u32 k) { switch (k) { case 0: return 519; case 1: return 512; case 2: return 513; case 3: return 514; case 4: return 515; case 5: return 516; case 6: return 517; case 7: return 518; } return 519; }
void f(T* t, u32 k) { t->a = k; t->b = g(k); }
// as ._Z1fP1Tj 00b4812c
