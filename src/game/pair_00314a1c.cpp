#include "wkc2.h"
extern "C" void fn_000bf800(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
extern "C" { void fn_00bc3740(void*); void fn_00bc37a0(void*); }
extern "C" { void fn_0030f668(void*); void fn_0030f910(void*); }
struct A1 { char p[264]; int f264; char q[264]; s16 f532; char r[18]; A1() { fn_0030f668(this); } ~A1() { fn_0030f910(this); } };
extern "C" void fn_0052869c(void*); extern "C" void fn_005297d8(void*); struct A2 { char p[44]; A2() { fn_0052869c(this); } ~A2() { fn_005297d8(this); }  };
extern "C" void fn_004a1e64(void*); extern "C" void fn_004a1d9c(void*); struct A3 { char p[44]; A3() { fn_004a1e64(this); } ~A3() { fn_004a1d9c(this); }  };
extern "C" void fn_005c9c4c(void*); extern "C" void fn_005c9b84(void*); struct A4 { char p[40]; A4() { fn_005c9c4c(this); } ~A4() { fn_005c9b84(this); }  };
extern "C" void fn_00bc6860(void*); extern "C" void fn_00bc6870(void*); struct A5 { char p[48]; A5() { fn_00bc6860(this); } ~A5() { fn_00bc6870(this); }  };
struct Rf { void* h; Rf() { h = 0; } ~Rf() { if (h) { fn_00bc3740(h); h = 0; } } }; struct T3 { Rf a[3]; }; struct R3 { int z[3]; T3 a; T3 b; };
struct D_00314a1c { virtual ~D_00314a1c(); virtual void k(); A1 a; A2 b; A3 c; A4 d; A5 e; X x; char g[4]; R3 r; D_00314a1c(); };
void operator delete(void*) __asm__("fn_01056574");
D_00314a1c::~D_00314a1c() { }
