#include "wkc2.h"
#include "wkc2.h"
struct S { char z[404]; u32 a[16]; int n; }; extern "C" { void* fn_00055504(S*, int, int, int, int); u32 fn_00057d9c(S*, void*, int, void*, void*); }
extern "C" int fn_00045ed8(S* s, int a, int b, int c, void* d, void* e, int f) { void* p = fn_00055504(s, a, b, c, f); s->a[s->n] = fn_00057d9c(s, p, c, d, e); s->n++; return 0; }
