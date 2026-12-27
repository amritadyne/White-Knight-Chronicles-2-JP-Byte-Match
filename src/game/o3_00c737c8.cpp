extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <class T_00c737c8> struct Ar_00c737c8 { u32 cap; u32 n; T_00c737c8** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c737c8*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c737c8() { clr(); } };
struct stub_C_00c737c8 { virtual ~stub_C_00c737c8(); int z; };
struct Bf_00c737c8 { u32 n; char* p; ~Bf_00c737c8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct X_00c737c8 : stub_C_00c737c8 { Bf_00c737c8 b; virtual ~X_00c737c8() {} };
struct P_00c737c8 : X_00c737c8 { virtual ~P_00c737c8() {} };
struct stub_Q_00c737c8 { int z[3]; ~stub_Q_00c737c8(); };
struct T_00c737c8 : P_00c737c8 { stub_Q_00c737c8 q; Ar_00c737c8<void> a, c; virtual ~T_00c737c8(); };
T_00c737c8::~T_00c737c8() {}
// as ._ZN10T_00c737c8D1Ev 00c737c8
