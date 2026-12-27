#include "wkc2.h"
static inline int inc(volatile int* c) { ++*c; return *c; } static inline int dec(volatile int* c) { --*c; return *c; } struct O { virtual ~O(); volatile int n; }; struct Rp { O* p; ~Rp() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } };
extern "C" void fn_000bf800(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
extern "C" void fn_000368d4(void*, int);
struct Z { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; int f24; void clr(int x) { fn_000368d4(this, x); } void c() { f0 = -1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f17 = 0; f18 = 1; f20 = 0; clr(0); } }; struct E : Z { E() { c(); } ~E() { clr(1); } };
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_00528a0c(void* p) { stub_any(); }
extern "C" void fn_000330c8(void*); struct M1 { char p[28]; ~M1() { fn_000330c8(this); }  };
struct E40 : Z { char q[12]; ~E40() { clr(1); } }; struct M2 { char p[3052]; ~M2() { stub_00528a0c(this); } };
struct D_0052dbac { X x; Rp r; E e; M1 a; M2 b; E40 c[5]; ~D_0052dbac(); };
D_0052dbac::~D_0052dbac() { }
