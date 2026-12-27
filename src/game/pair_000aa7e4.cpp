#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct hkBase { virtual ~hkBase() {} virtual void v1(); }; struct hkRef : hkBase { u16 sz; u16 ref; hkRef() { ref = 1; } virtual void v2(); }; typedef hkRef K0;
template <class E> static inline void clr(hkArray<E>& a) { if (a.cap >= 0) fn_00bc3c50(tls_r.f_0, a.d, (a.cap & 0x3fffffff) * sizeof(E), 24); a.d = 0; a.cap = (a.cap & 0x40000000) | 0x80000000; a.n = 0; } struct hkB1 { char b; operator bool() const { return b; } }; struct E64 { char p[64]; }; struct It { char p[64]; u8 b; }; struct P { virtual ~P(); virtual void k(); int z[2]; hkArray<It*> a; }; extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3f90(void*, It*); }
struct D_000aa7e4 : hkRef { void* f8; P* f12; bool b16; char q[7]; bool b24; char q2[23]; hkArray<E64> a; hkArray<u16> b; virtual ~D_000aa7e4(); virtual void k(); };
D_000aa7e4::~D_000aa7e4() { if (b24) { fn_00bc3a20(fn_00096b70()); hkArray<It*>& l = f12->a; for (int i = 0; i < l.n; i++) if (l.d[i]->b) fn_00bc3f90(fn_00096b70(), l.d[i]); fn_00bc3a40(fn_00096b70()); } if (b16) delete f12; clr(a); if (f8) fn_00bc3a10(f8); }
