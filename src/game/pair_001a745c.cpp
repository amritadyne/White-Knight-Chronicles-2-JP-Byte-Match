#include "wkc2.h"
struct E { char p[256]; int k; char q[60]; }; struct S { char p[268]; u32 n; u32 e; }; extern "C" static void __attribute__((noinline)) stub_001a5c8c(S* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_001a6d10(S* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_001a745c(S* s) { for (u32 i = 0; i < s->n; i++) { switch (((E*)(s->e + i * 320))->k) { case 1: stub_001a5c8c(s, (void*)i); break; case 2: stub_001a6d10(s, (void*)i); break; } } }
}
