extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T> struct Ar { u32 cap; u32 n; T** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar() { clr(); } };
struct Op { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct Vv { virtual ~Vv(); };
struct L0 : stub_C { Vv* f; Ar<void> m1; Ar<void> m2; virtual ~L0() {} };
struct T : L0 { Op m0; Op m1; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); } };
T::~T() { if (f) delete f; }
// as ._ZN1TD0Ev 00af12e4
