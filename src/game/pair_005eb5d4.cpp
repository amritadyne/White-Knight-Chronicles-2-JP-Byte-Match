#include "wkc2.h"
struct S { u16 a, b; u8 c, d[10]; u32 e[10]; };
extern "C" void fn_005eb5d4(S* s) { s->a = 0; s->b = 0; s->c = 0; for (int i = 0; i < 10; i++) { s->d[i] = 0; s->e[i] = 0; } }
