#include "wkc2.h"
struct R { char p[208]; vec v; }; struct G { void* a; void* b; }; extern "C" { extern G* g_005284c4_0; u32 fn_002e9830(void*); R* fn_001684d8(void*, u32); } struct S { char p[1616]; vec v; u8 k; };
extern "C" {
extern "C" void fn_005284c4(S* s) { void* a = g_005284c4_0->a; void* b = g_005284c4_0->b; if (!a || !b) return; if (s->k != 3) return; R* r = fn_001684d8(b, fn_002e9830(a)); if (r) s->v = r->v; }
}
