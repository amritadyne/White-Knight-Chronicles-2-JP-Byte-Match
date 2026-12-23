extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c809c0 { char c[K]; };
struct Op_00c809c0 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c809c0() { clr(); } };
template <int K> struct Pn_00c809c0 { Kt_00c809c0<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c809c0() { clr(); } };
struct stub_C_00c809c0 { virtual ~stub_C_00c809c0(); int z; };
struct L0_00c809c0 : stub_C_00c809c0 {  virtual ~L0_00c809c0() {} };
struct T_00c809c0 : L0_00c809c0 { Pn_00c809c0<4> m0; Pn_00c809c0<64> m1; int z2[1]; Op_00c809c0 m2; virtual ~T_00c809c0(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00c809c0::~T_00c809c0() {}
// as ._ZN10T_00c809c0D0Ev 00c809c0
