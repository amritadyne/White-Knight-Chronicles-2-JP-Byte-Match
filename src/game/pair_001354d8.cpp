#include "wkc2.h"
#include "wkc2.h"
struct S { char z[272]; char a[168]; int k; char z1[2]; bool b; char z2; char q[8]; }; extern "C" void fn_00032870(void*);
extern "C" void fn_001354d8(S* s, int f) { if (s->k) { fn_00032870(s->a); s->k = 0; } if (s->b && f) { fn_00032870(s->q); s->b = 0; } }
