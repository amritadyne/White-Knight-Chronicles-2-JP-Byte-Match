#include "wkc2.h"
#include "wkc2.h"
struct T25 { u32 a[25]; }; extern const T25 g_011b5050[]; struct T { char z[38]; u8 b[64]; }; struct S { int z; T* t; };
extern "C" void fn_0041e510(S* s, u32 k, u8 v) { if (!s->t) return; T25 a = g_011b5050[1]; for (u8 i = 0; a.a[i]; i++) if (a.a[i] == k) s->t->b[i] = v; }
