extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00d151c8 { u32 f_0; };
extern __thread Mm_00d151c8 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00d151c8> struct Hk_00d151c8 { T_00d151c8* d; int n; int cap; T_00d151c8& operator[](int i) { return d[i]; } ~Hk_00d151c8() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00d151c8), 24); } };
struct B0_00d151c8 { virtual ~B0_00d151c8() {} };
struct RO_00d151c8 : B0_00d151c8 { u16 size; s16 refs; RO_00d151c8() : refs(1) {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00d151c8*)p)->size, 5); } };
struct X_00d151c8 : RO_00d151c8 { virtual ~X_00d151c8() {} };
struct Y_00d151c8 : X_00d151c8 { virtual ~Y_00d151c8() {} };
struct T_00d151c8 : Y_00d151c8 { u8 own; void* p; int z; Hk_00d151c8<void*> a, b; virtual ~T_00d151c8(); };
T_00d151c8::~T_00d151c8() { Hk_00d151c8<void*>& x = a; for (int i = 0; i < x.n; i++) fn_00c922e8(x[i]); Hk_00d151c8<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); if (p && own) fn_00c90708(tls_00bdd1b0_0.f_0, p); }
// as ._ZN10T_00d151c8D1Ev 00d151c8
