#include "wkc2.h"
struct T { char z[6]; u16 st; }; struct S { char z[774388]; u16 a, b; char z1[81640]; int x; }; struct G { char z[1244]; u8 a, b; }; extern "C" { extern G g_014a6300; u8 fn_0012fee0(void*, u16, int, int); }
extern "C" int fn_00106410(S* s, T* t) { switch (t->st) { case 0: if (!fn_0012fee0(&s->x, s->a, 5, 0)) return 1; s->a += 5; t->st = 1; g_014a6300.b = 0; return 0; case 1: g_014a6300.b++; if (g_014a6300.b > 2) t->st = 0; return 0; case 2: return 1; } return 0; }
