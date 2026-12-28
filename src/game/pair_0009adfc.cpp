#include "wkc2.h"
typedef vector float vf; struct V { vf v; }; struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual V a(); virtual void y(); virtual V b(); }; struct S { O* o; }; extern "C" static void __attribute__((noinline)) stub_0009a75c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_0009adfc(S* s, V* a, V* b) { stub_0009a75c(s); *a = s->o->a(); *b = s->o->b(); }
}
