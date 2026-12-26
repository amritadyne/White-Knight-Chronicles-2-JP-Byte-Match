extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct T; struct En { bool b; u32 n; };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool v3(En*); virtual void v4(); virtual void v5(); };
extern "C" { static __attribute__((noinline)) void fn_00ae4078(T* a0, u32 a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
void f(T* t) { En e; while (t->v3(&e)) { fn_00ae4078(t, (u32)e.n); if (e.b) { t->v4(); f(t); t->v5(); } } }
// as ._Z1fP1T 00ae4374
