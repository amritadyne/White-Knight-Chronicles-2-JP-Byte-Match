#include "wkc2.h"
#include <altivec.h>
extern "C" float fn_00bc2f20(float, float);
struct V4 { __vector float v; }; static inline float an(const float* p) { __vector float v = vec_ld(0, p); return fn_00bc2f20(vec_extract(v, 0), vec_extract(v, 2)); }
struct P { int a, b; float f8, f12; }; struct S { char f0[272]; int k272, k276; char f1[40]; __vector float v0, v1, v2; char f2[16]; float f384, f388, f392; };  

extern "C" static void __attribute__((noinline)) stub_006a5934(S* p0, float* p1, float, float) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static u8 __attribute__((noinline)) stub_006a57e8(S* p0, float) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_006a58f0(S* p0, float, int p2) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006a58a8(S* p0, float, int p2) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_006a5db0(S* s, P* p) { if (s->k272 != 2) return; float a = an((const float*)&s->v0); float b = an((const float*)&s->v1); float c = an((const float*)&s->v2); s->f392 = a - c; if (s->f392 <= 0.0f) s->f392 += 6.2831853f; s->f388 = b - c; if (s->f388 <= 0.0f) s->f388 += 6.2831853f;
stub_006a5934(s, &s->f384, s->f388, p->f12 * 6.2831853f); if (p->a == 1) stub_006a58a8(s, 0.5f, 0); else if (p->a == 3) { if (p->b == 0) p->a = 0; else stub_006a58f0(s, 0.5f, 0); }
if (stub_006a57e8(s, p->f12)) { if (s->k276 == 2) { p->a = 2; s->k276 = 0; } else if (s->k276 == 4) { p->a = 0; s->k276 = 0; } } }
