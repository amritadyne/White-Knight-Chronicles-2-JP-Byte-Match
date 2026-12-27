#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct RB { int v; u16 sz; RB(u32, const void*, u32) __asm__("fn_00bc3ca0"); char w[344]; HKNEW(49) }; struct Sh { int a, b; u32 ud; }; extern "C" char g_015571c0[];
struct S { u32 id; int z; u32 hi; char p[20]; RB* rb; char q[68]; bool on, off; };
extern "C" void fn_000986dc(S* s, Sh* i) { if (s->rb) return; if (s->off) return; u32 id = (s->hi << 16) | s->id; i->ud = (u32)s; Sh* k = i; s->rb = new RB((u32)k, g_015571c0, id); s->on = 1; }
