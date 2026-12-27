extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct T_00ae4374; struct En_00ae4374 { bool b; u32 n; };
struct T_00ae4374 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool v3(En_00ae4374*); virtual void v4(); virtual void v5(); };
extern "C" { static __attribute__((noinline)) void stub_fn_00ae4078(T_00ae4374* a0, u32 a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
void f_00ae4374(T_00ae4374* t) { En_00ae4374 e; while (t->v3(&e)) { stub_fn_00ae4078(t, (u32)e.n); if (e.b) { t->v4(); f_00ae4374(t); t->v5(); } } }
// as ._Z10f_00ae4374P10T_00ae4374 00ae4374
