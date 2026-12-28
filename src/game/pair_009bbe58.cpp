#include "wkc2.h"
extern "C" { void fn_0105a868(void*); void fn_00bc8190(void*); void fn_0105a928(void*); int fn_0105a948(void*, void*); int fn_010579e8(int); struct X { char p[6400]; int a; }; extern struct { X* a; void* b; } g_009bbe58_0; }
extern "C" {
extern "C" void fn_009bbe58(void) { long long l; fn_0105a868(g_009bbe58_0.b); if (g_009bbe58_0.b) fn_00bc8190(g_009bbe58_0.b); g_009bbe58_0.b = 0; fn_0105a928(g_009bbe58_0.a); X* x = g_009bbe58_0.a; if (__builtin_expect(fn_0105a948(x, &l) == 0, 1)) { if (x->a) fn_010579e8(80); } fn_00bc8190(g_009bbe58_0.a); g_009bbe58_0.a = 0; fn_010579e8(80); }
}
