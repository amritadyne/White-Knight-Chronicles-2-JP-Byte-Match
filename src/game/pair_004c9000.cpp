#include "wkc2.h"
enum ZE1_ { ZE1__a = 0, ZE1__b = 255 } __attribute__((packed));

enum ZE0_ { ZE0__a = 0, ZE0__b = 255 } __attribute__((packed));

struct H { char p[12]; u32 v; char q[4]; u32 b; }; struct R { u32 z[5]; }; struct S { ZE0_ on; ZE1_ k; char p[2]; union { H* h; char h__[4]; }; u32 v; u32 i; }; extern "C" static void __attribute__((noinline)) stub_004c8fdc(R* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
void fn_004c9000(S* s, H* h, u32 i, u8 k) { s->h = h; s->v = h->v; s->i = i; s->on = (ZE0_)(1); stub_004c8fdc((R*)h->b + i); s->k = (ZE1_)(k); }
}
