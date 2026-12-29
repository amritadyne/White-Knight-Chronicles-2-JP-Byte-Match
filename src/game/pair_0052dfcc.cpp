#include "wkc2.h"
static inline int inc(volatile int* c) { ++*c; return *c; } static inline int dec(volatile int* c) { --*c; return *c; } struct O { virtual ~O(); volatile int n; }; struct Rp { O* p; Rp() : p(0) {} Rp(O* q) : p(q) { if (p) inc(&p->n); } void rel() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } ~Rp() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } void operator=(const Rp& o) { if (this != &o) { rel(); p = o.p; if (p) inc(&p->n); } } };
extern "C" { void fn_000bf800(void*); void em(void*); extern void* g_0135d160[]; }
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
extern "C" void fn_000368d4(void*, int);
struct Z0 { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; Z0() { f0 = -1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f17 = 0; f18 = 1; f20 = 0; } };
struct Z : Z0 { int f24; void clr(int x) { fn_000368d4(this, x); } }; struct E : Z { E() { clr(0); } ~E() { clr(1); } };
extern "C" void __attribute__((noinline)) stub_00528b2c(void* p) { __asm__ __volatile__("nop"); __asm__ __volatile__("nop"); }
extern "C" void __attribute__((noinline)) stub_00528a0c(void* p) { em(p); em(p); }
extern "C" void __attribute__((noinline)) stub_0052aaa4(void* p) { em(p); em(p); }
struct M1 { char p[28]; M1() __asm__("fn_000330c0"); ~M1() __asm__("fn_000330c8"); };
struct E40 : E { char q[12]; E40() {} ~E40() {} }; struct M2 { char p[1300]; u8 b1300; void set(u8 v) { b1300 = v; } char p2[1751]; M2() { stub_00528b2c(this); } ~M2() { stub_00528a0c(this); } };
struct D_0052dfcc { X x; Rp r; E e; M1 a; M2 b; E40 c[5]; D_0052dfcc(); };
D_0052dfcc::D_0052dfcc() { b.b1300 = 0; r = Rp(0); stub_0052aaa4(this); }
