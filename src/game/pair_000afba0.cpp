#include "wkc2.h"

extern "C" { void* fn_00bc3b50(void* mem, int n, int cls); void fn_00bc3c50(void* mem, void* p, int n, int cls); } struct tlsr { void* f_0; }; extern __thread tlsr tls_00bdd1b0_0;
extern "C" { extern void* g_01368068[]; extern void* g_013562e8[]; extern void* g_01355ea0[]; extern char g_015790c0[]; void fn_00bc3c80(void*); void* fn_00bc40b0(void*); void em(void*); }
struct Bo { char b; ~Bo() {} }; struct T0 {}; struct HB { u8 b; }; struct SS { void* p[3]; SS(u32 a) __asm__("fn_00bc4080"); ~SS() __asm__("fn_00bc4110"); };
struct XC { char p[132]; XC() __asm__("fn_00bc40a0"); ~XC() __asm__("fn_00bc4400"); void a(void*) __asm__("fn_00bc43d0"); void* b() __asm__("fn_00bc43e0"); void* c(void*) __asm__("fn_00bc43f0"); };  
extern "C" HB fn_00bc4090(SS*);
static inline void* mem() { return tls_00bdd1b0_0.f_0; } struct Hkh { int v; u16 sz; };
struct PK { void* operator new(__SIZE_TYPE__ n) { Hkh* h = (Hkh*)fn_00bc3b50(tls_00bdd1b0_0.f_0, n, 6); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hkh*)p)->sz, 6); } PK() __asm__("fn_00bc40a0"); virtual ~PK(); virtual void v2(); virtual void v3(); virtual void v4(void*); virtual void v5(); virtual void* v6(void*); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void* v13(); char q[124]; };
struct HK { u32 d; u32 n; int c; HK() : d(0), n(0), c(0x80000000) {} ~HK() { if ((int)c >= 0) fn_00bc3c50(tls_00bdd1b0_0.f_0, (void*)d, (c & 0x3fffffff) * 2, 24); } };
struct R00 { virtual ~R00() {} virtual void k(); }; struct R0 : R00 { u16 sz; u16 rc; R0() : rc(1) {} virtual ~R0(); virtual void k(); }; inline R0::~R0() {}
extern "C" static void __attribute__((noinline)) stub_000ae948(void* p0) { fn_00bc3c80(p0); __asm__ volatile ("" : : "r"(p0)); }
enum EN { EN0, EN1 }; struct W1 { u32 v; W1(int n) { v = n; } }; struct W2 { void* v; W2(int n) { v = (void*)n; } }; union U1 { u32 v; float f; U1(int n) { v = n; } }; struct W3 { u32 v; W3(int n) : v(n) {} }; struct W4 { void* v; W4(int n) : v((void*)n) {} ~W4() {} }; struct W5 { u16* v; W5(int n) : v((u16*)n) {} }; struct W6 { u32 v; W6(int n) { set(n); } void set(u32 x) { v = x; } }; struct W7 { u8 v[4]; W7(int n) { *(u32*)v = n; } }; typedef u32 __attribute__((may_alias)) ua;
struct PA0; struct PB0;
struct D_000afba0 : R0 { PB0* k8; bool b12; bool b13; float f16; char q1[60]; float f80; u32 k84; bool b88, b89; u32 q90; PB0* k96; PB0* k100; PB0* k104; PB0* k108; void* k112; void* k116; HK a; void* k132; void* k136; u16* k140; D_000afba0(u32 pa); virtual ~D_000afba0(); virtual void k(); };
D_000afba0::D_000afba0(u32 pa) : k8(0), b12(0), b13(0), f16(1.0f), f80(0), k84(0), b88(0), b89(0), k96(0), k100(0), k104(0), k108(0), k112(0), k116(0), k132(0), k136(0), k140(0) {  SS s(pa); if (fn_00bc4090(&s).b) { XC o; o.a(s.p[2]); k132 = o.b(); fn_00bc3c80(k132); k136 = o.c(fn_00bc40b0(g_015790c0)); stub_000ae948(this); } }
