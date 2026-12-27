#include "wkc2.h"
#include "wkc2.h"
struct T25 { u32 a[25]; }; extern const T25 g_011b5050[]; struct T { char z[38]; u8 b[64]; }; struct S { int z; T* t; };
extern "C" int fn_0041daf4(S* s, u32 k) { T* t = s->t; if (t) { T25 a = g_011b5050[0]; for (u8 i = 0; a.a[i]; i++) if (a.a[i] == k) return t->b[i]; } return 0; }
