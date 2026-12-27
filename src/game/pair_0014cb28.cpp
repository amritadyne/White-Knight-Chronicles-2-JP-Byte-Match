#include "wkc2.h"
#include "wkc2.h"
struct S { S() {} u8 z[272]; union { struct { u64 on : 1; u64 z1 : 63; }; u64 q; }; u32 get() { return on; } char z2[8]; bool m[24]; int k; }; extern "C" { int fn_0105b188(void*); int fn_0105af28(void*); }
extern "C" { static int __attribute__((noinline)) stub_0014c370(S* p0, void* p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_0014cb28(S* s, void* p) { u32 x_0 = s->k; if (x_0 || !s->get()) return 0; if (fn_0105b188(s->m)) return 0; int r = stub_0014c370(s, p); fn_0105af28(s->m); return r ? 1 : 0;}
