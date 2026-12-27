#include "wkc2.h"
struct E { int z[3]; u16 a[62]; }; struct S { E e[7]; int k[7]; u8 f; }; extern "C" void fn_01058848(int); 
extern "C" void fn_000178a0(S* s) { for (int i = 0; i < 7; i++) { for (int j = 0; j < 62; j++) s->e[i].a[j] = 0; s->k[i] = -1; } fn_01058848(7); s->f = 1; }
