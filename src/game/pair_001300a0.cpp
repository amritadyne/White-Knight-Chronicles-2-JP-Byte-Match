#include "wkc2.h"
struct FW_ { u32 v; void off(u32 m) { v &= ~m; } void on(u32 m) { v |= m; } bool is(u32 m) const { return (v & m) != 0; } };

struct K1 { char p[284]; void* m; }; struct K2 { char p[8]; K1* k; }; struct G { char p[108]; K2* a; char q[16]; void* b; }; extern "C" { extern G* g_001300a0_0; u32 fn_003f4658(void*); u32 fn_003f4660(void*); void fn_000f9d88(void*); void fn_003f818c(void*, void*, int); } struct S { char p[272]; FW_ fw1_; };
extern "C" {
void fn_001300a0(S* s) { void* m = g_001300a0_0->a->k->m; void* b = g_001300a0_0->b; u32 e = fn_003f4658(m); u16 n = fn_003f4660(m); fn_000f9d88(b); s->fw1_.off(0x400u); for (u16 i = 0; i < n; i++) { fn_003f818c(m, (void*)e, 0); e += 152; } }
}
