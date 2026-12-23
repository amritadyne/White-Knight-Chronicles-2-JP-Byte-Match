extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <class T_00c734b0> struct Ar_00c734b0 { u32 cap; u32 n; T_00c734b0** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c734b0*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c734b0() { clr(); } };
struct stub_C_00c734b0 { virtual ~stub_C_00c734b0(); int z; };
struct Bf_00c734b0 { u32 n; char* p; ~Bf_00c734b0() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct X_00c734b0 : stub_C_00c734b0 { Bf_00c734b0 b; virtual ~X_00c734b0() {} };
struct P_00c734b0 : X_00c734b0 { virtual ~P_00c734b0() {} };
struct stub_Q_00c734b0 { int z[3]; ~stub_Q_00c734b0(); };
struct T_00c734b0 : P_00c734b0 { stub_Q_00c734b0 q; Ar_00c734b0<void> a, c; virtual ~T_00c734b0(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); } };
T_00c734b0::~T_00c734b0() {}
// as ._ZN10T_00c734b0D0Ev 00c734b0
