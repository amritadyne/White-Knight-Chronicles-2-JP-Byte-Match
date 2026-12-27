#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0002f08c(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct E; struct S { char p[80]; E* e[4]; };
extern "C" E* fn_0002f140(S* s) { E* e = 0; for (int i = 0; i < 4; i++) if (s->e[i]) { e = s->e[i]; break; } if (e) stub_0002f08c(s, e); return e; }
