#include "wkc2.h"
struct R { u32 k; R() { k = 0; } }; struct S { void* p; }; extern "C" { void* fn_00562e6c(void*, int); int fn_005604ec(void*, u16, R*); int fn_0059a0f4(R*); int fn_0059a1c4(R*); } extern "C" static u32 __attribute__((noinline)) stub_00559934(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0055a234(S* s) { void* p = fn_00562e6c(s->p, 0); R l[128]; int n = fn_005604ec(p, stub_00559934(s), l); u8 r = 0; for (int i = 0; i != n; i++) if (fn_0059a0f4(&l[i]) == 0x3f1ba056) r |= fn_0059a1c4(&l[i]); return (u8)r; }
}
