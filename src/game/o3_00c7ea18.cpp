extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7ea18 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7ea18() { clr(); } };
struct Op_00c7ea18 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7ea18() { clr(); } };
template <int K> struct Pn_00c7ea18 { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c7ea18() { clr(); } };
struct stub_C_00c7ea18 { virtual ~stub_C_00c7ea18(); int z; };
struct L0_00c7ea18 : stub_C_00c7ea18 { Bf_00c7ea18 m0; virtual ~L0_00c7ea18() {} };
struct L1_00c7ea18 : L0_00c7ea18 {  virtual ~L1_00c7ea18() {} };
struct T_00c7ea18 : L1_00c7ea18 { Pn_00c7ea18<48> m0; Pn_00c7ea18<48> m1; Op_00c7ea18 m2; virtual ~T_00c7ea18(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00c7ea18::~T_00c7ea18() {}
// as ._ZN10T_00c7ea18D0Ev 00c7ea18
