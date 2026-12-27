#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0033477c(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct E { char p[2316]; }; struct S { char p[108]; E e[6]; char q[2268]; int cur; };
extern "C" void fn_0033587c(S* s, int i) { E* e = &s->e[i]; if (e) { int o = s->cur; s->cur = i; stub_0033477c(e, s); s->cur = o; } }
