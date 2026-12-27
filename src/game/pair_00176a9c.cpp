#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct C { int v; u16 sz; C(void*, const HV&) __asm__("fn_000a9f04"); char w[72]; HKNEW(21) }; struct S { char p[1308]; C* c; };
extern "C" int fn_00176a9c(S* s, void* a) { if (!a || s->c) return 0; s->c = new C(a, HV(0.0f, 0.0f, 0.0f)); if (!s->c) return 0; return 1; }
