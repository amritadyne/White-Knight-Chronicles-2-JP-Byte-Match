#include "wkc2.h"
extern "C" void fn_000e9958(void*, int); extern "C" void fn_000e98e4(void*);
struct S { int a0, b0; void* a[16]; int n; };
extern "C" void fn_000ec7e4(S* s, void* p) { fn_000e9958(s, 0); int n = s->n; s->a[n] = p; s->n = n + 1; fn_000e98e4(s); }
