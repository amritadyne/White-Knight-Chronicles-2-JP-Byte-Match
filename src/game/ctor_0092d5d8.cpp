#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { int a; M() { fn_00bc8bd0(this); } };
struct D_0092d5d8 { X x; M m; char q[4004]; u32 f4280, f4284, f4288, f4292; char r[20]; u32 f4316; char s[1040]; u64 b0 : 37, b1 : 1, b2 : 1, b3 : 25; u16 f5368; char u[6]; bool f5376, f5377; D_0092d5d8(); };
D_0092d5d8::D_0092d5d8() {
b1=1;
f4280=0;
f4284=0;
f4288=0;
f4316=512;
f4292=0;
b2=0;
f5376=0;
f5377=0;
f5368=0;
}
struct D_0092d6d8 { X x; M m; char q[4004]; u32 f4280, f4284, f4288, f4292; char r[20]; u32 f4316; char s[1040]; u64 b0 : 37, b1 : 1, b2 : 1, b3 : 25; u16 f5368; char u[6]; bool f5376, f5377; D_0092d6d8(); };
D_0092d6d8::D_0092d6d8() {
b1=1;
f4280=0;
f4284=0;
f4288=0;
f4316=512;
f4292=0;
b2=0;
f5376=0;
f5377=0;
f5368=0;
}
