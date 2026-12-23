extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T> struct Ar { u32 cap; u32 n; T** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar() { clr(); } };
struct Bf { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf() { clr(); } };
template <int K> struct Pn { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct L0 : stub_C { Bf m0; virtual ~L0() {} };
struct L1 : L0 {  virtual ~L1() {} };
struct T : L1 { int z0[12]; Pn<16> m0; Ar<void> m1; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 96); } };
T::~T() {}
// as ._ZN1TD0Ev 00b0cc3c
