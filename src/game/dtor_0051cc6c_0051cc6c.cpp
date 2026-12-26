#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
extern "C" void __attribute__((noinline)) stub_0051cc1c(void*) { stub_any(); }
#include "wkc2_ref.h"
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
struct E { int a[7]; ~E() { fn_000368d4(this, 1); } };
struct D_0051cc6c { X x; char p[68]; E e; Ref<2> r; ~D_0051cc6c(); };
D_0051cc6c::~D_0051cc6c() { stub_0051cc1c(this); }
