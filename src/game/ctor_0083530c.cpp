#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { int a; M() { fn_00bc8bd0(this); } };
struct D_0083530c { X x; M m; char q[4004]; u32 f4280, f4284; char r[4]; u32 f4292, f4296, f4300; char s[38]; bool f4342; D_0083530c(); };
D_0083530c::D_0083530c() {
f4280 = 0;
f4342 = 0;
f4284 = 0;
f4300 = 0;
f4296 = 0;
f4292 = 0;
}
struct D_008353ec { X x; M m; char q[4004]; u32 f4280, f4284; char r[4]; u32 f4292, f4296, f4300; char s[38]; bool f4342; D_008353ec(); };
D_008353ec::D_008353ec() {
f4280 = 0;
f4342 = 0;
f4284 = 0;
f4300 = 0;
f4296 = 0;
f4292 = 0;
}
