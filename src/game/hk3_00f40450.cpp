extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00f40450_00f40450 { u32 f_0; };
extern __thread Mm_00f40450_00f40450 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" void fn_00c922e8(void*);
struct E_00f40450_00f40450 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(); int z[2]; u8 f; bool is() const { return f & 1; } u8& fl() { return f; } };
struct Hk_00f40450_00f40450 { E_00f40450_00f40450** d; int n; int cap; E_00f40450_00f40450*& operator[](int i) { return d[i]; } ~Hk_00f40450_00f40450() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); } };
struct stub_Bs_00f40450_00f40450 { u16 ms, rc; virtual ~stub_Bs_00f40450_00f40450(); int z[9]; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((stub_Bs_00f40450_00f40450*)p)->ms, 20); } };
struct OT_00f40450_00f40450 : stub_Bs_00f40450_00f40450 { Hk_00f40450_00f40450 a; virtual ~OT_00f40450_00f40450(); };
OT_00f40450_00f40450::~OT_00f40450_00f40450() { Hk_00f40450_00f40450& b = a; int n = b.n; for (int i = 0; i < n; i++) { E_00f40450_00f40450* e = b[i]; if (!e->is()) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e); } b.n = 0; }
// as ._ZN20OT_00f40450_00f40450D0Ev 00f40450
