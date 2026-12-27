extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c7f7d4 { char c[K]; };
struct Bf_00c7f7d4 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7f7d4() { clr(); } };
struct Op_00c7f7d4 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7f7d4() { clr(); } };
template <int K> struct Pn_00c7f7d4 { Kt_00c7f7d4<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7f7d4() { clr(); } };
struct stub_C_00c7f7d4 { virtual ~stub_C_00c7f7d4(); int z; };
struct L0_00c7f7d4 : stub_C_00c7f7d4 { Bf_00c7f7d4 m0; virtual ~L0_00c7f7d4() {} };
struct L1_00c7f7d4 : L0_00c7f7d4 {  virtual ~L1_00c7f7d4() {} };
struct T_00c7f7d4 : L1_00c7f7d4 { int z0[1]; Pn_00c7f7d4<64> m0; Pn_00c7f7d4<48> m1; Pn_00c7f7d4<16> m2; Pn_00c7f7d4<64> m3; Pn_00c7f7d4<16> m4; Op_00c7f7d4 m5; virtual ~T_00c7f7d4(); };
T_00c7f7d4::~T_00c7f7d4() {}
// as ._ZN10T_00c7f7d4D1Ev 00c7f7d4
