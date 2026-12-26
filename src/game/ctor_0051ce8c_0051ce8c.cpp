#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
extern "C" void __attribute__((noinline)) stub_0051c5f8(void*, int, int) { stub_any(); }
#include "wkc2_ref.h"
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
struct E { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; int f24; E() {
f0=-1;
f18=1;
f4=0;
f8=0;
f12=0;
f16=0;
f17=0;
f20=0;
fn_000368d4(this, 0); } ~E() { fn_000368d4(this, 1); } };
struct D_0051ce8c { X x; char p[68]; E e; Ref<2> r; D_0051ce8c(); };
D_0051ce8c::D_0051ce8c() : x(this) { stub_0051c5f8(this, 0, 0); }
