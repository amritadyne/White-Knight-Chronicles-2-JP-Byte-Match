extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7bbe8 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7bbe8() { clr(); } };
struct Op_00c7bbe8 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7bbe8() { clr(); } };
template <int K> struct Av_00c7bbe8 { u32 cap; u32 n; void* d; void clr() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } ~Av_00c7bbe8() { clr(); } };
struct E_00c7bbe8 { Op_00c7bbe8 a; };
template <class T_00c7bbe8> struct Vd_00c7bbe8 { u32 cap; u32 n; T_00c7bbe8* d; void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c7bbe8(); fn_00b2e380(d, cap * sizeof(T_00c7bbe8)); d = 0; cap = 0; n = 0; } } ~Vd_00c7bbe8() { clr(); } };
struct stub_C_00c7bbe8 { virtual ~stub_C_00c7bbe8(); int z; };
struct L0_00c7bbe8 : stub_C_00c7bbe8 { int z0[1]; Vd_00c7bbe8<E_00c7bbe8> m0; Vd_00c7bbe8<E_00c7bbe8> m1; virtual ~L0_00c7bbe8() {} };
struct L1_00c7bbe8 : L0_00c7bbe8 {  virtual ~L1_00c7bbe8() {} };
struct T_00c7bbe8 : L1_00c7bbe8 { Av_00c7bbe8<12> m0; virtual ~T_00c7bbe8(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 48); } };
T_00c7bbe8::~T_00c7bbe8() {}
// as ._ZN10T_00c7bbe8D0Ev 00c7bbe8
