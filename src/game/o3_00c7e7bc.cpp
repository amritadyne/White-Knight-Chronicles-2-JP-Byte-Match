extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7e7bc { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7e7bc() { clr(); } };
struct Op_00c7e7bc { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7e7bc() { clr(); } };
template <int K> struct Pn_00c7e7bc { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7e7bc() { clr(); } };
struct stub_C_00c7e7bc { virtual ~stub_C_00c7e7bc(); int z; };
struct L0_00c7e7bc : stub_C_00c7e7bc { Bf_00c7e7bc m0; virtual ~L0_00c7e7bc() {} };
struct L1_00c7e7bc : L0_00c7e7bc {  virtual ~L1_00c7e7bc() {} };
struct T_00c7e7bc : L1_00c7e7bc { Pn_00c7e7bc<16> m0; Pn_00c7e7bc<16> m1; Op_00c7e7bc m2; virtual ~T_00c7e7bc(); };
T_00c7e7bc::~T_00c7e7bc() {}
// as ._ZN10T_00c7e7bcD1Ev 00c7e7bc
