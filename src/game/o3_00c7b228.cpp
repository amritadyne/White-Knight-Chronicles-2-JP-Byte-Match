extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c7b228_00c7b228 { char c[K]; };
struct Op_00c7b228_00c7b228 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7b228_00c7b228() { unsigned long long h = (u32)this; if (((Op_00c7b228_00c7b228*)(u32)h)->p) { fn_00b2decc(((Op_00c7b228_00c7b228*)(u32)h)->p); ((Op_00c7b228_00c7b228*)(u32)h)->p = 0; } } };
template <int K> struct Pn_00c7b228_00c7b228 { Kt_00c7b228_00c7b228<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7b228_00c7b228() { clr(); } };
struct stub_C_00c7b228_00c7b228 { virtual ~stub_C_00c7b228_00c7b228(); int z; };
struct L0_00c7b228_00c7b228 : stub_C_00c7b228_00c7b228 {  virtual ~L0_00c7b228_00c7b228() {} };
struct M_00c7b228_00c7b228 : L0_00c7b228_00c7b228 { Pn_00c7b228_00c7b228<4> m0; Pn_00c7b228_00c7b228<64> m1; int z2[1]; Op_00c7b228_00c7b228 m2; virtual ~M_00c7b228_00c7b228() {} void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
struct T_00c7b228_00c7b228 : M_00c7b228_00c7b228 { virtual ~T_00c7b228_00c7b228(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00c7b228_00c7b228::~T_00c7b228_00c7b228() {}
// as ._ZN19T_00c7b228_00c7b228D0Ev 00c7b228
