#include "wkc2.h"
#include "wkc2_ref.h"
struct P2 { u32 z; Res a, b; };
extern "C" void fn_000da03c(void*, Res, Res);
extern "C" void stub_any();
extern "C" P2* fn_000737dc(int);
extern "C" void __attribute__((noinline)) stub_000dbbb0(void*, int) { stub_any(); }
struct A { char p[92]; char s[4]; };
extern "C" void fn_000dc50c(A* t) { stub_000dbbb0(t, 0); P2* o = fn_000737dc(2); Res a(o->a), b(o->b); fn_000da03c(t->s, b, a); }
