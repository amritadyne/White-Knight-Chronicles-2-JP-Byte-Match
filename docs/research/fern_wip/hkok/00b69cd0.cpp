extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void go(); };
struct AA { int cap; int n; O** a; O** b() { return a; } O** e() { return a + n; } };
struct T { int z[56]; AA l; };
extern "C" { static __attribute__((noinline)) void stub_00b69b78(void* a) { __asm__ volatile ("" : : "r"(a) : "memory"); } }
extern "C" void fn_00b69cd0(T* t) { AA* l = &t->l; stub_00b69b78(t); O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go(); }
// as .fn_00b69cd0 00b69cd0
