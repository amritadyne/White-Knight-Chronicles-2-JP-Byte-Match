extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c80b40 { char c[K]; };
struct Op_00c80b40 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c80b40() { clr(); } };
template <int K> struct Pn_00c80b40 { Kt_00c80b40<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c80b40() { clr(); } };
struct stub_C_00c80b40 { virtual ~stub_C_00c80b40(); int z; };
struct L0_00c80b40 : stub_C_00c80b40 {  virtual ~L0_00c80b40() {} };
struct T_00c80b40 : L0_00c80b40 { Pn_00c80b40<4> m0; Pn_00c80b40<64> m1; int z2[1]; Op_00c80b40 m2; virtual ~T_00c80b40(); };
T_00c80b40::~T_00c80b40() {}
// as ._ZN10T_00c80b40D1Ev 00c80b40
