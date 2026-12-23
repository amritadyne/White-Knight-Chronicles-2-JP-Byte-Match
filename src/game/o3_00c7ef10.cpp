extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c7ef10> struct Ar_00c7ef10 { u32 cap; u32 n; T_00c7ef10** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c7ef10*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c7ef10() { clr(); } };
struct Bf_00c7ef10 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7ef10() { clr(); } };
struct stub_C_00c7ef10 { virtual ~stub_C_00c7ef10(); int z; };
struct L0_00c7ef10 : stub_C_00c7ef10 { Bf_00c7ef10 m0; virtual ~L0_00c7ef10() {} };
struct L1_00c7ef10 : L0_00c7ef10 {  virtual ~L1_00c7ef10() {} };
struct L2_00c7ef10 : L1_00c7ef10 {  virtual ~L2_00c7ef10() {} };
struct L3_00c7ef10 : L2_00c7ef10 { int z0[52]; Ar_00c7ef10<void> m0; virtual ~L3_00c7ef10() {} };
struct T_00c7ef10 : L3_00c7ef10 {  virtual ~T_00c7ef10(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 336); } };
T_00c7ef10::~T_00c7ef10() {}
// as ._ZN10T_00c7ef10D0Ev 00c7ef10
