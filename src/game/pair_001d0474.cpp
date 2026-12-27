#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_001cf528(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct T { int a, b; u32 v; int c, d; }; struct Q { T* p; T* g(u32 i) { return p ? p + i : 0; } }; struct S { char p[1028]; u16 n; char q0[6]; Q* q; u32 c() { return n; } bool ok(u32 i) { return i < n; } };
extern "C" void fn_001d0474(S* s, u32 i) { if (s->ok(i)) stub_001cf528(s, s->q->g(i)->v); }
