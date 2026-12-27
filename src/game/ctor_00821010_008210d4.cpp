#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00c424d4(void*) throw();
extern "C" void fn_00c4272c(void*);
extern "C" void fn_001fd188(void*);
extern "C" void __attribute__((noinline)) stub_0081f538(void* p) { stub_any(); }
struct Em { ~Em() {} };

struct M { int a[3]; M() { fn_00c424d4(this); } ~M() { fn_00c4272c(this); } };
struct E_008210d4 : Em { char c[160]; E_008210d4() { stub_0081f538(this); }  };
struct D_008210d4  { E_008210d4 e[9]; M m1, m2; char r[28]; int n; D_008210d4(); };
D_008210d4::D_008210d4() { fn_001fd188(&n); }
