extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7f2d8 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7f2d8() { clr(); } };
struct Op_00c7f2d8 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7f2d8() { clr(); } };
struct E_00c7f2d8 { Op_00c7f2d8 a; int b; };
template <class T_00c7f2d8> struct Vd_00c7f2d8 { u32 cap; u32 n; T_00c7f2d8* d; void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c7f2d8(); fn_00b2e380(d, cap * sizeof(T_00c7f2d8)); d = 0; cap = 0; n = 0; } } ~Vd_00c7f2d8() { clr(); } };
struct stub_C_00c7f2d8 { virtual ~stub_C_00c7f2d8(); int z; };
struct T_00c7f2d8 : stub_C_00c7f2d8 { Op_00c7f2d8 m0; Op_00c7f2d8 m1; Vd_00c7f2d8<E_00c7f2d8> m2; virtual ~T_00c7f2d8(); };
T_00c7f2d8::~T_00c7f2d8() {}
// as ._ZN10T_00c7f2d8D1Ev 00c7f2d8
