extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c78c80 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c78c80() { clr(); } };
struct Op_00c78c80 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c78c80() { clr(); } };
struct E_00c78c80 { int z[13]; Bf_00c78c80 a, b; };
template <class T_00c78c80> struct Vd_00c78c80 { u32 cap; u32 n; T_00c78c80* d; void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c78c80(); fn_00b2e380(d, cap * sizeof(T_00c78c80)); d = 0; cap = 0; n = 0; } } ~Vd_00c78c80() { clr(); } };
struct stub_C_00c78c80 { virtual ~stub_C_00c78c80(); int z; };
struct L0_00c78c80 : stub_C_00c78c80 { Bf_00c78c80 m0; virtual ~L0_00c78c80() {} };
struct L1_00c78c80 : L0_00c78c80 {  virtual ~L1_00c78c80() {} };
struct T_00c78c80 : L1_00c78c80 { int z0[1]; Vd_00c78c80<E_00c78c80> m0; virtual ~T_00c78c80(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 32); } };
T_00c78c80::~T_00c78c80() {}
// as ._ZN10T_00c78c80D0Ev 00c78c80
