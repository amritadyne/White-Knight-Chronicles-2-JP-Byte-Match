#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00c424d4(void*) throw();
extern "C" void fn_00c4272c(void*);
extern "C" void fn_001fd188(void*);
extern "C" void __attribute__((noinline)) stub_0081f538(void* p) { stub_any(); }
struct Em { ~Em() {} };

struct M { int a[3]; M() { fn_00c424d4(this); } ~M() { fn_00c4272c(this); } };
struct E_00821010 : Em { char c[160]; E_00821010() { stub_0081f538(this); }  };
struct D_00821010  { E_00821010 e[9]; M m1, m2; char r[28]; int n; D_00821010(); };
D_00821010::D_00821010() { fn_001fd188(&n); }
