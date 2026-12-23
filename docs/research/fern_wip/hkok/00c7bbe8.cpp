extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf() { clr(); } };
struct Op { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op() { clr(); } };
template <int K> struct Av { u32 cap; u32 n; void* d; void clr() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } ~Av() { clr(); } };
struct E { Op a; };
template <class T> struct Vd { u32 cap; u32 n; T* d; void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } ~Vd() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct L0 : stub_C { int z0[1]; Vd<E> m0; Vd<E> m1; virtual ~L0() {} };
struct L1 : L0 {  virtual ~L1() {} };
struct T : L1 { Av<12> m0; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 48); } };
T::~T() {}
// as ._ZN1TD0Ev 00c7bbe8
