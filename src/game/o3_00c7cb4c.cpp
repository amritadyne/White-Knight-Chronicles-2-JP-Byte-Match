extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt_00c7cb4c { char c[K]; };
struct Op_00c7cb4c { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7cb4c() { clr(); } };
template <int K> struct Pn_00c7cb4c { Kt_00c7cb4c<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7cb4c() { clr(); } };
struct stub_C_00c7cb4c { virtual ~stub_C_00c7cb4c(); int z; };
struct L0_00c7cb4c : stub_C_00c7cb4c {  virtual ~L0_00c7cb4c() {} };
struct L1_00c7cb4c : L0_00c7cb4c { int z0[1]; Op_00c7cb4c m0; virtual ~L1_00c7cb4c() {} };
struct T_00c7cb4c : L1_00c7cb4c { Pn_00c7cb4c<8> m0; virtual ~T_00c7cb4c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 24); } };
T_00c7cb4c::~T_00c7cb4c() {}
// as ._ZN10T_00c7cb4cD0Ev 00c7cb4c
