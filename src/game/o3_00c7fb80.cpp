extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c7fb80 { char c[K]; };
struct Bf_00c7fb80 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7fb80() { clr(); } };
struct Op_00c7fb80 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7fb80() { clr(); } };
template <int K> struct Pn_00c7fb80 { Kt_00c7fb80<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7fb80() { clr(); } };
struct stub_C_00c7fb80 { virtual ~stub_C_00c7fb80(); int z; };
struct L0_00c7fb80 : stub_C_00c7fb80 { Bf_00c7fb80 m0; virtual ~L0_00c7fb80() {} };
struct L1_00c7fb80 : L0_00c7fb80 {  virtual ~L1_00c7fb80() {} };
struct T_00c7fb80 : L1_00c7fb80 { int z0[1]; Pn_00c7fb80<64> m0; Pn_00c7fb80<48> m1; Pn_00c7fb80<16> m2; Pn_00c7fb80<64> m3; Pn_00c7fb80<16> m4; Op_00c7fb80 m5; virtual ~T_00c7fb80(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 64); } };
T_00c7fb80::~T_00c7fb80() {}
// as ._ZN10T_00c7fb80D0Ev 00c7fb80
