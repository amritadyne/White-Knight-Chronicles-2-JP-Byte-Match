#include "wkc2.h"
enum ZE0_ { ZE0__a = -2147483647 - 1, ZE0__b = 0x7fffffff };

struct W { char p[132]; int a; ZE0_ b; char q[548]; u16 c, d; }; struct S { char p[612]; W* w; char q[14100]; int k; }; extern "C" static void __attribute__((noinline)) stub_006b04f4(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_006b0434(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_006b056c(S* s, int a, u16 b, u16 c) { stub_006b04f4(s, s->k, 1); W* w = s->w; w->a = s->k; s->k = 11; w->b = (ZE0_)(a); w->c = b; w->d = c; stub_006b0434(s, 11, 0); return 1; }
}
