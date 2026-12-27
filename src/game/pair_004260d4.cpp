#include "wkc2.h"
#include "wkc2.h"
struct H { char z[8]; u32 a; int z1; u32 x0 : 16, n : 4, x1 : 12; }; struct It { u32 p; char z[12]; It(u32 a) { p = a; } }; extern "C" u8 fn_00431c98(It*);
extern "C" int fn_004260d4(H** p) { int n = (*p)->n; for (int i = 0; i != n; i++) { It t((*p)->a + i * 24); if (fn_00431c98(&t) == 10) return 1; } return 0; }
