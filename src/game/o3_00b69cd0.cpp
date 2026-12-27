extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b69cd0> struct Ar_00b69cd0 { T_00b69cd0* d; int n; int cap; T_00b69cd0& operator[](int i) { return d[i]; } };
struct O_00b69cd0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void go(); };
struct AA_00b69cd0 { int cap; int n; O_00b69cd0** a; O_00b69cd0** b() { return a; } O_00b69cd0** e() { return a + n; } };
struct T_00b69cd0 { int z[56]; AA_00b69cd0 l; };
extern "C" { static __attribute__((noinline)) void stub_00b69b78(void* a) { __asm__ volatile ("" : : "r"(a) : "memory"); } }
extern "C" void fn_00b69cd0(T_00b69cd0* t) { AA_00b69cd0* l = &t->l; stub_00b69b78(t); O_00b69cd0** e = l->e(); for (O_00b69cd0** p = l->b(); e != p; p++) (*p)->go(); }
// as .fn_00b69cd0 00b69cd0
