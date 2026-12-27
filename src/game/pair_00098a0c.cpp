#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct V3 { float x, y, z; }; struct Box { int v; u16 sz; Box(const HV&, float) __asm__("fn_00bc3cd0"); char w[40]; HKNEW(40) }; struct O;
extern "C" { static void __attribute__((noinline)) stub_00097f78(O* o) { __asm__ volatile ("" : : "r"(o)); } static void __attribute__((noinline)) stub_00097e70(O* o, int a) { __asm__ volatile ("" : : "r"(o), "r"(a)); } static void __attribute__((noinline)) stub_00097e88(O* o, int a) { __asm__ volatile ("" : : "r"(o), "r"(a)); } static void __attribute__((noinline)) stub_00097e9c(O* o, int a) { __asm__ volatile ("" : : "r"(o), "r"(a)); } extern "C" void stub_any(); static void __attribute__((noinline)) stub_000986dc(O* o, Box* a) { if (!a) stub_any(); __asm__ volatile ("" : : "r"(o), "r"(a)); } }
extern "C" O* fn_00098a0c(int a, V3* b, float c, int d, float e) { O* o = (O*)fn_00bc3cc0(108); stub_00097f78(o); if (o) { Box* x = new Box(HV(b->x * 0.5f, b->y * 0.5f, b->z * 0.5f), e); stub_00097e70(o, a); stub_00097e88(o, d); stub_00097e9c(o, 1); stub_000986dc(o, x); fn_00bc3a10(x); } return o; }
