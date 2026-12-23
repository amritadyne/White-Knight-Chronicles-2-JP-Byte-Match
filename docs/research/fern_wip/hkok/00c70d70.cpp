extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Kt { char c[K]; };
template <class T> struct Ar { u32 cap; u32 n; T** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar() { clr(); } };
template <int K> struct Pn { Kt<K>* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct L0 : stub_C {  virtual ~L0() {} };
struct T : L0 { int z0[10]; Ar<void> m0; Pn<16> m1; int zz; struct Ex { int z[5]; Pn<4> p; } ex[16]; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 528); } };
T::~T() {}
// as ._ZN1TD0Ev 00c70d70
