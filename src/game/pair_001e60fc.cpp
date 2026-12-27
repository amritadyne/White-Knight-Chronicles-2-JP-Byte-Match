#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct C { int v; u16 sz; C(void*, int, const HV&, int, int) __asm__("fn_000a838c"); char w[72]; HKNEW(21) }; struct HX { int z; struct { u32 off; u32* base; void* get() { return (void*)(*base + off); } } h; }; struct P { char p[8124]; C* c; char q[1084]; HX* hx; void* sh() { if (!hx) return 0; return hx->h.get(); } }; struct G { char p[48]; void** t; char q[8]; P* p60; void* find(void* n, int* i); P* get() { return p60; } }; extern G* g_014dc254; struct GH { G* p; GH(G* q) : p(q) {} G* operator->() const { return p; } }; static inline G* inst() { return g_014dc254; } struct PH { P* p; }; extern "C" { void* fn_00041bd0(void*); void* fn_00038db0(void*, void*, int*); } inline void* G::find(void* n, int* i) { return fn_00038db0(*t, n, i); }
extern "C" int fn_001e60fc(void* v, int n) { if (n != 1) return 0; void* name = fn_00041bd0(v); G* g = g_014dc254; int idx = 0; void* q = fn_00038db0(*g_014dc254->t, name, &idx); if (!q) return 0; P* p = g->get(); if (!p) return 0; if (!p->sh()) return 0; p->c = new C(q, idx, HV(0.0f, 0.0f, 0.0f), 24, 0); return 1;}
