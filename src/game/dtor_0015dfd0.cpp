extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void __attribute__((noinline)) stub_0015df44(void* p0, u32 p1, void* p2) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_001575bc(void* p0) { stub_any(); }
extern "C" void fn_001b29bc(void*);
struct P_0015dfd0 { u32* p; P_0015dfd0() { p = 0; } ~P_0015dfd0() { if (p) { fn_00032f00(*p); p = 0; } } };
struct T_0015dfd0 { char p[52]; void* m; };
extern "C" void fn_0015dfd0(T_0015dfd0* t) { for (s64 i = 0; i != 19; i++) { P_0015dfd0 p; stub_0015df44(t, i, &p); } stub_001575bc(t); if (t->m) fn_001b29bc(t->m); }
// as .fn_0015dfd0 0015dfd0
