extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <class T_00c728f8_00c728f8> struct Ar_00c728f8_00c728f8 { u32 cap; u32 n; T_00c728f8_00c728f8** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c728f8_00c728f8*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c728f8_00c728f8() { clr(); } };
struct stub_C_00c728f8_00c728f8 { virtual ~stub_C_00c728f8_00c728f8(); int z; };
struct Bf_00c728f8_00c728f8 { u32 n; char* p; ~Bf_00c728f8_00c728f8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct X_00c728f8_00c728f8 : stub_C_00c728f8_00c728f8 { Bf_00c728f8_00c728f8 b; virtual ~X_00c728f8_00c728f8() {} };
struct P_00c728f8_00c728f8 : X_00c728f8_00c728f8 { virtual ~P_00c728f8_00c728f8() {} };
static inline void rl_00c728f8(void*& e) { if (e) { fn_00b2decc(e); e = 0; } } static inline void rp_00c728f8(void** e) { if (*e) { fn_00b2decc(*e); *e = 0; } } struct Q_00c728f8_00c728f8 { void* p; ~Q_00c728f8_00c728f8() { rl_00c728f8(p); } };
struct T_00c728f8_00c728f8 : P_00c728f8_00c728f8 { int w; Q_00c728f8_00c728f8 q1, q2, q3; Ar_00c728f8_00c728f8<void> a, c; virtual ~T_00c728f8_00c728f8(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 112); } };
T_00c728f8_00c728f8::~T_00c728f8_00c728f8() {}
// as ._ZN19T_00c728f8_00c728f8D0Ev 00c728f8
