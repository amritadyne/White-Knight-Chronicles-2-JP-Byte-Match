extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <class T> struct Ar { u32 cap; u32 n; T** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct Bf { u32 n; char* p; ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct X : stub_C { Bf b; virtual ~X() {} };
struct P : X { virtual ~P() {} };
struct stub_Q { int z[3]; ~stub_Q(); };
struct T : P { stub_Q q; Ar<void> a, c; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); } };
T::~T() {}
// as ._ZN1TD0Ev 00c734b0
