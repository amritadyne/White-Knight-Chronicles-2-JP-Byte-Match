#include "wkc2.h"
extern "C" { void* fn_00bc3b50(void*, int, int); void fn_00bc3c50(void*, const void*, int, int); void fn_00c8f930(void*, const void*, int, int); void* fn_00bc3cc0(int); void fn_00bc3a10(void*); }
struct tlsr { void* f_0; }; extern __thread tlsr tls_r;
struct HkB { int v; u16 sz; };
#define HKNEW(c) void* operator new(__SIZE_TYPE__ n) { HkB* h = (HkB*)fn_00bc3b50(tls_r.f_0, n, c); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_r.f_0, p, ((HkB*)p)->sz, c); }
template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };
struct V4 { float x, y, z, w; } __attribute__((aligned(16)));
struct HV { __vector float v; HV() {} HV(__vector float a) : v(a) {} HV(float x, float y, float z, float w = 0.0f) { V4 q; q.x = x; q.y = y; q.z = z; q.w = w; v = *(__vector float*)&q; } };
struct Ma { u32 v; ~Ma() __asm__("fn_00c1a29c"); }; struct Mb { u32 v; ~Mb() __asm__("fn_00c1a2c0"); }; struct Mc { u32 v; ~Mc() __asm__("fn_00c1a2e4"); }; struct Md { u32 v; ~Md() __asm__("fn_00c1a308"); }; struct Me { u32 v[19]; ~Me() __asm__("fn_00099124"); }; struct Mp { u32 v; ~Mp() __asm__("fn_00c1a32c"); }; struct Pr { Mp a, b; }; struct Su { char p[48]; hkArray<u32> a; Me m; };
struct D_002ce4f4 { char p[84]; Pr e[3]; char q[28]; Su s; Md d; Mc c; Mb b; Ma a; ~D_002ce4f4(); };
D_002ce4f4::~D_002ce4f4() {}
