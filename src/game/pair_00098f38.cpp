#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct hkRef { u16 sz; u16 ref; hkRef() { ref = 1; } virtual ~hkRef() {} virtual void v2(); }; struct K0 : hkRef { virtual void k0(); };
template <class E> static inline void clr(hkArray<E>& a) { if (a.cap >= 0) fn_00bc3c50(tls_r.f_0, a.d, (a.cap & 0x3fffffff) * sizeof(E), 24); a.n = 0; a.cap = (a.cap & 0x40000000) | 0x80000000; a.d = 0; } struct S3 { int a, b, c; }; extern "C" { S3 fn_0002b48c(s64); void fn_0002b8ec(S3, void*, u32); } struct S { char p[36]; hkArray<void*> a; void* f48; u32 f52; };
extern "C" { extern void stub_any(); static void __attribute__((noinline)) stub_00098310(S* p) { if (!p) stub_any(); __asm__ volatile ("" : : "r"(p)); } }
extern "C" void fn_00098f38(S* s) { stub_00098310(s); hkArray<void*>& a = s->a; int n = a.n; for (int i = 0; i < n; i++) { if (a.d[i]) fn_00bc3a10(a.d[i]); a.d[i] = 0; } clr(a); if (s->f48) { fn_0002b8ec(fn_0002b48c(10), s->f48, s->f52); s->f48 = 0; s->f52 = 0; } }
