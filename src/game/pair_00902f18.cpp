#include "wkc2.h"
extern "C" void fn_00bc8ba0(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
extern "C" void fn_00bc90e0(void*, int);
struct Z { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; int f24; void clr(int x) { fn_00bc90e0(this, x); } void c() { f0 = -1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f17 = 0; f18 = 1; f20 = 0; clr(0); } }; struct E : Z { E() { c(); } ~E() { clr(1); } };
extern "C" void fn_00bc8bd0(void*); extern "C" void fn_00bc8b90(void*); struct M1 { char p[4008]; M1() { fn_00bc8bd0(this); } ~M1() { fn_00bc8b90(this); }  };
struct D_00902f18 { X x; char g[72]; M1 a; M1 b; int f; char h[40]; E e[5]; D_00902f18(); };
D_00902f18::D_00902f18() : x(this) { f = 0; }
