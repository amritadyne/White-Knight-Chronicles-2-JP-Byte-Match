extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00f40210 { u32 f_0; };
extern __thread Mm_00f40210 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" void fn_00c922e8(void*);
struct E_00f40210 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(); int z[2]; u8 f; bool is() const { return f & 1; } u8& fl() { return f; } };
struct Hk_00f40210 { E_00f40210** d; int n; int cap; E_00f40210*& operator[](int i) { return d[i]; } ~Hk_00f40210() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); } };
struct stub_Bs_00f40210 { virtual ~stub_Bs_00f40210(); int z[10]; };
struct T_00f40210 : stub_Bs_00f40210 { Hk_00f40210 a; virtual ~T_00f40210(); };
T_00f40210::~T_00f40210() { Hk_00f40210& b = a; int n = b.n; for (int i = 0; i < n; i++) { E_00f40210* e = b[i]; if (!e->is()) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e); } b.n = 0; }
// as ._ZN10T_00f40210D1Ev 00f40210
