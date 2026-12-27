extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0068e848(void*) { stub_any(); }
#include "wkc2_ref.h"
struct IB { int k; RefArr a; ~IB() {} };

struct RA2 { void* p; void f() { if (p) { fn_00bc3750(p); p = 0; } } ~RA2() { f(); } };
struct I2 { int k; RA2 a; };
struct I3B { RA2 a; }; 
struct I4 { int k; void* p; ~I4() { if (p) { fn_00bc3750(p); p = 0; } } };
struct I5B { int k; void* p; ~I5B() { if (p) { fn_00bc3750(p); p = 0; } } }; struct I5 : I5B {}; struct I6 { int k; struct Q : RefArr {} a; };
struct Arr2 { I6 e[2]; };
struct Bk : RefBase { int n; Arr2 e;
 void operator delete(void* p) { fn_000f3500(0, p, 20); } int release() { ref_dec(&n); if (ref_get(&n) == 0) { delete this; } return 1; } };
struct Rf { Bk* p; void free() { if (p) { if (p->release() == 0) delete p; p = 0; } } Rf() { p = 0; } ~Rf() { free(); } };
struct D_0068ec40 { virtual void k(); char p[144]; u32 f148; Rf r; D_0068ec40(); };
D_0068ec40::D_0068ec40() { f148 = 0; stub_0068e848(this); }

