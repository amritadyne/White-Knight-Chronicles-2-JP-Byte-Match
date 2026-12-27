#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct hkRef { u16 sz; u16 ref; hkRef() { ref = 1; } virtual ~hkRef() {} virtual void v2(); }; typedef hkRef K0;
struct hkR { float v; hkR() {} void operator=(float f) { v = f; } }; struct M3 { HV c0, c1, c2; HV& col(int i) { return (&c0)[i]; } }; struct MP { float vol, mass; HV com; M3 m; }; struct MPz : MP { MPz() { vol = 0.0f; mass = 0.0f; __vector float z = (__vector float)((__vector signed int)(0)); com.v = z; m.col(0).v = z; m.col(1).v = z; m.col(2).v = z; } }; struct CI { u32 id; void* sh; char p8[8]; __vector float pos, rot; char q[32]; M3 in; char r[16]; float mass; char s[32]; signed char type; char t[11]; CI() __asm__("fn_00bc4210"); }; struct RBd { int v; u16 sz; RBd(const CI&) __asm__("fn_00bc4420"); char w[536]; HKNEW(45) }; extern "C" const __vector float g_0120e210;
struct Cy { int v; u16 sz; Cy(const void*, const void*, float, float) __asm__("fn_00bc4520"); char w[88]; HKNEW(40) }; extern "C" void fn_00bc4530(const void*, const void*, float, float, MP*);
extern "C" RBd* fn_000ba618(void* a, void* b, float r, float mass, __vector float* pos, u32 id, float h) { Cy* s = new Cy(a, b, r, h); CI ci; if (mass == 0.0f) { ci.type = 5; } else { ci.mass = mass; MPz mp; fn_00bc4530(a, b, r, mass, &mp); ci.in.c0 = mp.m.col(0); ci.in.c1 = mp.m.col(1); ci.in.c2 = mp.m.col(2); ci.type = 3; } ci.id = id; ci.sh = s; ci.rot = g_0120e210; ci.pos = *pos; RBd* d = new RBd(ci); fn_00bc3a10(s); return d; }
