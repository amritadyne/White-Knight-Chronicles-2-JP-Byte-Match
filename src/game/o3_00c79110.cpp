extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c79110 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c79110() { clr(); } };
struct Op_00c79110 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c79110() { clr(); } };
struct E_00c79110 { Op_00c79110 a, b; int c; };
template <class T_00c79110> struct Vd_00c79110 { u32 cap; u32 n; T_00c79110* d; void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c79110(); fn_00b2e380(d, cap * sizeof(T_00c79110)); d = 0; cap = 0; n = 0; } } ~Vd_00c79110() { clr(); } };
struct stub_C_00c79110 { virtual ~stub_C_00c79110(); int z; };
struct L0_00c79110 : stub_C_00c79110 {  virtual ~L0_00c79110() {} };
struct T_00c79110 : L0_00c79110 { Op_00c79110 m0; Vd_00c79110<E_00c79110> m1; virtual ~T_00c79110(); };
T_00c79110::~T_00c79110() {}
// as ._ZN10T_00c79110D1Ev 00c79110
