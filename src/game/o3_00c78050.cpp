extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c78050> struct Ar_00c78050 { u32 cap; u32 n; T_00c78050** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c78050*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c78050() { clr(); } };
struct Bf_00c78050 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c78050() { clr(); } };
struct stub_C_00c78050 { virtual ~stub_C_00c78050(); int z; };
struct L0_00c78050 : stub_C_00c78050 { Bf_00c78050 m0; virtual ~L0_00c78050() {} };
struct L1_00c78050 : L0_00c78050 {  virtual ~L1_00c78050() {} };
struct L2_00c78050 : L1_00c78050 { int z0[2]; Ar_00c78050<void> m0; virtual ~L2_00c78050() {} };
struct T_00c78050 : L2_00c78050 {  virtual ~T_00c78050(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 48); } };
T_00c78050::~T_00c78050() {}
// as ._ZN10T_00c78050D0Ev 00c78050
