#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void* mem, int n, int cls); void fn_00bc3c50(void* mem, void* p, int n, int cls); void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3c90(void*, void*); } struct tlsr { void* f_0; }; extern __thread tlsr tls_00bdd1b0_0;
typedef __vector float vf4;
struct Hkh { int v; u16 sz; };
struct R00 { virtual ~R00() {} virtual void k(); }; struct R0 : R00 { u16 sz; u16 rc; R0() : rc(1) {} virtual ~R0(); virtual void k(); }; inline R0::~R0() {}
struct SH { void* operator new(__SIZE_TYPE__ n) { Hkh* h = (Hkh*)fn_00bc3b50(tls_00bdd1b0_0.f_0, n, 49); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hkh*)p)->sz, 49); } SH(vf4* v, int r) __asm__("fn_00bc4260"); char p[208]; };
struct Ph { virtual void a(); };
struct QB { u16 sz, rc; QB() : rc(1) {} virtual ~QB(); };
struct P2 { virtual void b(); virtual ~P2(); };
struct QS : R0 , P2 { void* operator new(__SIZE_TYPE__ n) { Hkh* h = (Hkh*)fn_00bc3b50(tls_00bdd1b0_0.f_0, n, 21); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hkh*)p)->sz, 21); } SH* s; QS(SH* x) : s(x) {} void b(); void k(); ~QS(); virtual void m(); };
struct D_000ac638 : R0 { void* k8; float k12; bool b16, b17; void* k20; float f24, f28; bool b32, b33; SH* k36; float f40, f44, f48; u32 k52[10]; D_000ac638(); virtual ~D_000ac638(); virtual void k(); };
D_000ac638::D_000ac638() : k12(0), b16(1), b17(1), k20(0), f24(5.0f), f28(1.0f), b32(0), b33(0), f40(50.0f), f44(50.0f), f48(50.0f) { vf4 v[2]; v[0] = (vf4){0,0,0,0}; v[1] = (vf4){0,0,0,0}; k36 = new SH(v, 5); fn_00bc3a20(fn_00096b70()); fn_00bc3c90(fn_00096b70(), k36); fn_00bc3a40(fn_00096b70()); k8 = (P2*)new QS(k36); for (int i = 0; i < 10; i++) k52[i] = 0; }
