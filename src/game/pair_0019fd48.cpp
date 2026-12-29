#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct E { int k0; s8 b[4]; int k8; u32 k12[4]; }; struct H { bool b:1; u8 z:7; char p[7]; }; struct HH { union { struct { u64 a:1, z:63; }; u64 c; }; bool g() const { return (c >> 63) & 1; } };
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) HH* stub_0019fd14(void* a0) { HH* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) E* stub_0019f8bc(HH* a0, void* a1) { E* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) int stub_0019f90c(HH* a0, u32 a1) { int r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }

extern "C" E* fn_0019fd48(void* a, const u8* o, u32* ids, int n, void* c) { HH* h = stub_0019fd14(c); if (h->g()) return 0; E* e = stub_0019f8bc(h, a); if (!e) return 0; if (!o) return 0; e->k0 = 1; for (int i = 0; i < 3; i++) { switch (o[i]) { case 'X': e->b[i] = -1; break; case 'Y': e->b[i] = -2; break; case 'Z': e->b[i] = -3; break; case 'x': e->b[i] = 1; break; case 'y': e->b[i] = 2; break; case 'z': e->b[i] = 3; break; default: e->b[0] = 1; e->b[1] = 2; e->b[2] = 3; break; } } if (n > 4) return 0; e->k8 = n; for (int i = 0; i < n; i++) { if (!stub_0019f90c(h, e->k12[i] = ids[i])) { e->k0 = 0; return 0; } } return e; }