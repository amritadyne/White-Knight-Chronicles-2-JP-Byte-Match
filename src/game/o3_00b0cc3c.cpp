extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00b0cc3c> struct Ar_00b0cc3c { u32 cap; u32 n; T_00b0cc3c** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00b0cc3c*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00b0cc3c() { clr(); } };
struct Bf_00b0cc3c { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00b0cc3c() { clr(); } };
template <int K> struct Pn_00b0cc3c { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00b0cc3c() { clr(); } };
struct stub_C_00b0cc3c { virtual ~stub_C_00b0cc3c(); int z; };
struct L0_00b0cc3c : stub_C_00b0cc3c { Bf_00b0cc3c m0; virtual ~L0_00b0cc3c() {} };
struct L1_00b0cc3c : L0_00b0cc3c {  virtual ~L1_00b0cc3c() {} };
struct T_00b0cc3c : L1_00b0cc3c { int z0[12]; Pn_00b0cc3c<16> m0; Ar_00b0cc3c<void> m1; virtual ~T_00b0cc3c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 96); } };
T_00b0cc3c::~T_00b0cc3c() {}
// as ._ZN10T_00b0cc3cD0Ev 00b0cc3c
