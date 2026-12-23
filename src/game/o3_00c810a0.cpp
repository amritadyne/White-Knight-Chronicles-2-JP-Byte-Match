extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c810a0> struct Ar_00c810a0 { u32 cap; u32 n; T_00c810a0** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c810a0*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c810a0() { clr(); } };
struct Op_00c810a0 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c810a0() { clr(); } };
struct stub_C_00c810a0 { virtual ~stub_C_00c810a0(); int z; };
struct L0_00c810a0 : stub_C_00c810a0 { int z0[1]; Ar_00c810a0<void> m0; Ar_00c810a0<void> m1; virtual ~L0_00c810a0() {} };
struct T_00c810a0 : L0_00c810a0 { int z0[3]; Op_00c810a0 m0; virtual ~T_00c810a0(); };
T_00c810a0::~T_00c810a0() {}
// as ._ZN10T_00c810a0D1Ev 00c810a0
