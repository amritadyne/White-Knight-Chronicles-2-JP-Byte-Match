#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00c8f930(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct Al { virtual void a(); virtual void f(int, u32, u32, u32); }; extern "C" Al* g_0150c410; struct Rt { u32 f4, f8, f12; virtual ~Rt() {} virtual void k(); void operator delete(void* p) { Rt* r = (Rt*)p; g_0150c410->f(1, r->f12, r->f4, r->f8); } }; struct RO { virtual ~RO(); virtual void del(); struct Cn { int a; int n; }* c; }; struct RO0 { virtual void a(); virtual void b(); struct Cn { int a; int n; }* c; }; struct Rh { u32* p; u32 off; RO0* get() { return (RO0*)(*p + off); } void rel() { if (p) { RO0* o = get(); if (--o->c->n == 0) o->b(); p = 0; off = 0; } } ~Rh() { rel(); } }; struct It { int a, b; void* k; }; extern "C" void fn_00bcbfb0(void*, void*); extern "C" void fn_00e0a6d0(void*, void*, It*); struct Ls { hkArray<It*> a; };
struct D_00937fc8 : Rt { void* f16; void* f20; Rh h; Ls l; virtual ~D_00937fc8(); virtual void k(); };
D_00937fc8::~D_00937fc8() { hkArray<It*>& a = l.a; fn_00bcbfb0(f20, f16); for (int i = 0; i < a.n; i++) { char l[8]; It* e = a.d[i]; if (e->k) fn_00e0a6d0(l, e->k, e); } }
