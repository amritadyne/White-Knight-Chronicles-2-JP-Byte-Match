#include "wkc2.h"
struct R { u8 a, b; }; struct S { char p[612]; R r; }; struct G { void* h; }; extern "C" { extern G* g_008b37e4_0; void fn_00bcaae0(void*, u64, int, u8); }
extern "C" {
extern "C" void fn_008b37e4(S* s, u64 k) { R* r = &s->r; if (r->a) { void* h = g_008b37e4_0->h; if (h) fn_00bcaae0(h, k, 0, r->b); } r->a = 0; r->b = 0; }
}
