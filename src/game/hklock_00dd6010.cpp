extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00dd6010 { u32 f_0; };
extern __thread Mm_00dd6010 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00dd6010> struct Hk_00dd6010 { T_00dd6010* d; int n; int cap; T_00dd6010& operator[](int i) { return d[i]; } ~Hk_00dd6010() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00dd6010), 24); } };
extern "C" void fn_00d84788(void*);
struct B0_00dd6010 { virtual ~B0_00dd6010() {} };
struct O_00dd6010 { char z[16]; virtual void k();  };
struct P_00dd6010 { Hk_00dd6010<void*> a; };
struct E_00dd6010 { char z[20]; Hk_00dd6010<void*> a; int y[8]; };
struct stub_B0_00dd6010 { char z[12]; virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void q0();  virtual ~stub_B0_00dd6010(); };
struct I2_00dd6010 { virtual void w0(); };
struct AE_00dd6010 { E_00dd6010* d; int n; int cap; E_00dd6010& operator[](int i) { return d[i]; } };
struct T_00dd6010 : stub_B0_00dd6010, I2_00dd6010 { char y[172]; AE_00dd6010 e; char x[20]; Hk_00dd6010<void*> p, q; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((u16*)p)[2], 40); } virtual ~T_00dd6010(); };
T_00dd6010::~T_00dd6010() { Hk_00dd6010<void*>& a = p; for (int i = 0; i < a.n; i++) fn_00c922e8(a[i]); for (int i = 0; i < e.n; i++) { E_00dd6010& g = e[i]; for (int j = 0; j < g.a.n; j++) fn_00c922e8(g.a[j]); } e.n = 0; Hk_00dd6010<void*>& c = q; for (int i = 0; i < c.n; i++) fn_00c922e8(c[i]); }
// as ._ZN10T_00dd6010D0Ev 00dd6010
