#include "wkc2.h"
extern "C" void fn_000bf800(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
extern "C" void fn_000368d4(void*, int);
struct Z { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; int f24; void clr(int x) { fn_000368d4(this, x); } void c() { f0 = -1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f17 = 0; f18 = 1; f20 = 0; clr(0); } }; struct E : Z { E() { c(); } ~E() { clr(1); } };
extern "C" void fn_00047d7c(void*); extern "C" void fn_0004694c(void*); struct M1 { char p[4008]; M1() { fn_00047d7c(this); } ~M1() { fn_0004694c(this); }  };
extern "C" void fn_000c005c(void*, const char*, int);
struct D_0080e37c { X x; M1 m; E e[3]; char g[92]; int f; D_0080e37c(); };
D_0080e37c::D_0080e37c() : x(this) { fn_000c005c(this, "LiveLogMenu", 28); f = 0; }
