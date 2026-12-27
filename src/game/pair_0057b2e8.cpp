#include "wkc2.h"
extern "C" { static u16 __attribute__((noinline)) stub_005795ec(void* p0, void* p1) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct B { int z; int k; char p[10]; u8 f; char q[89]; }; struct A { void* m; B b; int n; }; extern "C" void fn_00c2e84c(void*);
extern "C" u16 fn_0057b2e8(void* s, int k, u8 f) { A a; a.n = 0; fn_00c2e84c(&a.b); a.m = &a.b; a.b.k = k; a.b.f = f; return stub_005795ec(s, &a); }
