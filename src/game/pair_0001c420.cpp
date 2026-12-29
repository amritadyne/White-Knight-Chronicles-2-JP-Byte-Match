#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
static inline float cl(float v, float a, float b) { if (v < a) return a; return v > b ? b : v; }
static inline float mx(float a, float b) { return b < a ? a : b; } static inline float mn(float a, float b) { return b > a ? a : b; }
static inline float cr(const float& v, const float& a, const float& b) { return v < a ? a : (v > b ? b : v); }
struct P3 { struct Q { float v; int z[3]; } q[3]; inline float* at(u8 i) { switch (i) { case 0: return &q[0].v; case 1: return &q[1].v; case 2: return &q[2].v; } return 0;  } }; struct E { u32 z[2]; u32 k8; u32 z2[3]; int k24; char p[6]; u8 k34; char q[77]; }; struct C { u32 z; P3 p; inline float* at(u8 i) { switch (i) { case 0: return &p.q[0].v; case 1: return &p.q[1].v; case 2: return &p.q[2].v; } return 0; } }; struct S { char p[5344]; E b[3]; u32 z; P3 k5684; char r[5744-5732]; E a[128]; inline float* at(u8 i) { switch (i) { case 0: return &k5684.q[0].v; case 1: return &k5684.q[1].v; case 2: return &k5684.q[2].v; } return 0; } };
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0001c0e0(S* a0, E* a1, float a2, float a3) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1), "f"(a2), "f"(a3)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) C* stub_000194e4(S* a0, int a1) { C* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }

extern "C" void fn_0001c420(S* s, int kd, u8 ix, float w) { float v; v = cr(w, 0.0f, 1.0f); if (kd == 13) { float* p = s->at(ix); if (p) *p = v; for (int i = 0; i < 3; i++) { E* e = &s->b[i]; if (s->b[i].k34 && !(e->k8 & 4)) stub_0001c0e0(s, e, 1.0f, 0.0f); } } else if (kd == 12) { for (int i = 0; i < 11; i++) { C* c = stub_000194e4(s, i); if (c) { float* p = c->at(ix); if (p) *p = v; } } for (int i = 0; i < 128; i++) { if (s->a[i].k34) stub_0001c0e0(s, &s->a[i], 1.0f, 0.0f); } } else if ((u32)kd <= 10) { C* c = stub_000194e4(s, kd); if (!c) return; float* p = c->at(ix); if (p) *p = v; for (int i = 0; i < 128; i++) { E* e = &s->a[i]; if (s->a[i].k34 && e->k24 == kd) stub_0001c0e0(s, e, 1.0f, 0.0f); } } }