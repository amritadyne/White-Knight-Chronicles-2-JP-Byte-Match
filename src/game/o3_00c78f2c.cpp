extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c78f2c { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c78f2c() { clr(); } };
struct Op_00c78f2c { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c78f2c() { clr(); } };
struct E_00c78f2c { Op_00c78f2c a, b; int c; };
template <class T_00c78f2c> struct Vd_00c78f2c { u32 cap; u32 n; T_00c78f2c* d; void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c78f2c(); fn_00b2e380(d, cap * sizeof(T_00c78f2c)); d = 0; cap = 0; n = 0; } } ~Vd_00c78f2c() { clr(); } };
struct stub_C_00c78f2c { virtual ~stub_C_00c78f2c(); int z; };
struct L0_00c78f2c : stub_C_00c78f2c {  virtual ~L0_00c78f2c() {} };
struct T_00c78f2c : L0_00c78f2c { Op_00c78f2c m0; Vd_00c78f2c<E_00c78f2c> m1; virtual ~T_00c78f2c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 24); } };
T_00c78f2c::~T_00c78f2c() {}
// as ._ZN10T_00c78f2cD0Ev 00c78f2c
