#include "wkc2.h"
struct S { char p[76]; void* a; void* b; u32 n; u32 c, d; }; extern "C" void fn_00bc80a0(void*, int, u32);
extern "C" {
extern "C" bool fn_00962a10(S* s) { void* a = s->a; void* b = s->b; if (a && b) { u32 n = s->n * 4; fn_00bc80a0(a, 0, n); fn_00bc80a0(b, 0, n); s->c = 0; s->d = 0; return 1; } return 0; }
}
