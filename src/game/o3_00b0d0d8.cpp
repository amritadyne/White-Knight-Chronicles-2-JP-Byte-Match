extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00b0d0d8> struct Ar_00b0d0d8 { u32 cap; u32 n; T_00b0d0d8** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00b0d0d8*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00b0d0d8() { clr(); } };
struct Bf_00b0d0d8 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00b0d0d8() { clr(); } };
template <int K> struct Pn_00b0d0d8 { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00b0d0d8() { clr(); } };
struct stub_C_00b0d0d8 { virtual ~stub_C_00b0d0d8(); int z; };
struct L0_00b0d0d8 : stub_C_00b0d0d8 { Bf_00b0d0d8 m0; virtual ~L0_00b0d0d8() {} };
struct L1_00b0d0d8 : L0_00b0d0d8 {  virtual ~L1_00b0d0d8() {} };
struct T_00b0d0d8 : L1_00b0d0d8 { int z0[12]; Pn_00b0d0d8<16> m0; Ar_00b0d0d8<void> m1; virtual ~T_00b0d0d8(); };
T_00b0d0d8::~T_00b0d0d8() {}
// as ._ZN10T_00b0d0d8D1Ev 00b0d0d8
