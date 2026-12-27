#include "wkc2.h"
static inline u8 m(u8 k) { switch (k) { case 2: return 1; case 3: return 2; case 4: return 0; case 5: return 4; default: return k; } } struct S { char p[20]; u8 a[40]; };
extern "C" void fn_0059b894(S* s) { for (int i = 0; i < 40; i++) s->a[i] = m(s->a[i]); }
