#include "wkc2.h"
#include "wkc2_vmath.h"
struct V { vf4 v; V() {} V(const V& o) : v(o.v) {} }; struct P { virtual void f0(); virtual void f1(); virtual void f2(); virtual V f3(); }; struct S { P* p; };extern "C" { static void __attribute__((noinline)) stub_0009a75c(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" void fn_0009aeb0(S* s, V* o) { stub_0009a75c(s); *o = s->p->f3(); }
