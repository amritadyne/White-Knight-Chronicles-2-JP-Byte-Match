#include "wkc2.h"
#include "wkc2.h"
struct E { char z[60]; u8 b; char z1[3]; }; struct S { char z[332]; char q[4]; };
extern "C" { static void __attribute__((noinline)) stub_0052bca0(void* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_005287e4(void* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0052c404(S* s, E* e, int n) { if (!e || !n) return; for (int i = 0; n != i; i++, e++) { if (!(!e->b)) stub_005287e4(s->q, e); else stub_0052bca0(s->q, e); } }
