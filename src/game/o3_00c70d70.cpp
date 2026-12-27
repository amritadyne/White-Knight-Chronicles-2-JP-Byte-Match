extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c70d70 { char c[K]; };
template <class T_00c70d70> struct Ar_00c70d70 { u32 cap; u32 n; T_00c70d70** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c70d70*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c70d70() { clr(); } };
template <int K> struct Pn_00c70d70 { Kt_00c70d70<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c70d70() { clr(); } };
struct stub_C_00c70d70 { virtual ~stub_C_00c70d70(); int z; };
struct L0_00c70d70 : stub_C_00c70d70 {  virtual ~L0_00c70d70() {} };
struct T_00c70d70 : L0_00c70d70 { int z0[10]; Ar_00c70d70<void> m0; Pn_00c70d70<16> m1; int zz; struct Ex_00c70d70 { int z[5]; Pn_00c70d70<4> p; } ex[16]; virtual ~T_00c70d70(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 528); } };
T_00c70d70::~T_00c70d70() {}
// as ._ZN10T_00c70d70D0Ev 00c70d70
