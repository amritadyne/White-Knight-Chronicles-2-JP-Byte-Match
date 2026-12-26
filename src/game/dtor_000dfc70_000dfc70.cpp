#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
extern "C" void __attribute__((noinline)) stub_000df9c4(void*) { stub_any(); }
#include "wkc2_ref.h"
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct E { int a[7]; ~E() { fn_000368d4(this, 1); } };
struct D_000dfc70 { X x; char q[36]; E a, b; Ref<2> r; ~D_000dfc70(); };
D_000dfc70::~D_000dfc70() { stub_000df9c4(this); }
