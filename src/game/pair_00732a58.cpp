#include "wkc2.h"
struct E { E() {} u16 p, q; char z[52]; u16 y, a, x, b; char z2[8]; u8 c; bool z3[3]; }; struct S { char z[1180]; void* m; E e[5]; }; extern "C" { u32 fn_00046278(E*); u8 fn_006ada3c(void*);
extern "C" void fn_00732a58(S* s) { E* e = s->e; for (int i = 0; i < 5; i++, ++e) { fn_00046278(e); e->c = 1; if (i == 0) { e->a = 5; e->b = 20; e->y = 2; e->x = 2; } else if (i == 1) { e->a = 3; e->b = 3; } else if (i == 2) { u16 k = fn_006ada3c(s->m) ? 2 : 1; e->a = k; e->b = k; } else if (i == 4) { e->a = 2; e->b = 2; } } } }
