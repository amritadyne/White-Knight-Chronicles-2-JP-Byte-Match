#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00939130(void*, int);
extern "C" void fn_00939018(void*, int);
extern "C" void fn_0093900c(void*);
struct Rt { virtual ~Rt() {} virtual void k(); int a[3]; };
struct M { M(int a) __asm__("fn_00939130"); virtual ~M() { fn_0093900c(this); } virtual void k(); char p[140]; };
struct N { int a; N(int x) { fn_00939018(this, x); } };
struct D_009354ec : Rt { int f16, f20; M m; N n; D_009354ec(int a, int b); virtual void k(); };
D_009354ec::D_009354ec(int a, int b) : f16(b), f20(a), m(b), n(b) { }
struct D_009355a8 : Rt { int f16, f20; M m; N n; D_009355a8(int a, int b); virtual void k(); };
D_009355a8::D_009355a8(int a, int b) : f16(b), f20(a), m(b), n(b) { }
