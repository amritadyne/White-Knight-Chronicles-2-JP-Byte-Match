#include "wkc2.h"
struct PI { void* p; operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };
extern "C" int fn_00bc8ac0(u32); struct TT { char p[24]; PI id; bool on() { return id != -1 && fn_00bc8ac0(id) != 0; } }; struct S { char p[272]; TT t; char q[4412]; int st; int a, b; }; extern "C" int fn_00bc8ea0(void*, TT*); extern "C" static void __attribute__((noinline)) stub_008429e8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_008459e0(S* s, void* a, int b, int c) {  TT* t = &s->t; stub_008429e8(s); if (!t->on() || t->id == -1) t->id = fn_00bc8ea0(a, t); s->st = 4; s->b = b; s->a = c; return 1;  }
}
