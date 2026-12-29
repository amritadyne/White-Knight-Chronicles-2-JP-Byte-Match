#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct W2 { char p[76]; void* k76; }; struct G1 { char p[8]; W2* k8; int z; u8 b16; }; struct G2 { char pad0[72]; void* k72; char pad76[32]; G1* k108; char pad112[8]; void* k120; void* k124; void* k128; char pad132[12]; void* k144;  }; char ckG272[__builtin_offsetof(G2, k72) == 72 ? 1 : -1]; char ckG2108[__builtin_offsetof(G2, k108) == 108 ? 1 : -1]; char ckG2120[__builtin_offsetof(G2, k120) == 120 ? 1 : -1]; char ckG2124[__builtin_offsetof(G2, k124) == 124 ? 1 : -1]; char ckG2128[__builtin_offsetof(G2, k128) == 128 ? 1 : -1]; char ckG2144[__builtin_offsetof(G2, k144) == 144 ? 1 : -1];
 extern "C" { extern G2* g_014a54b8; }
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void* v4();}; struct P { char p[8]; u8 k8, k9; char q[82]; u8 k92; char r[23]; u8 k116; }; struct T { char p[22]; u16 n; u16* k24; int z; int k32; }; extern "C" { P* fn_004675b0(void*, void*); P* fn_00469418(void*, void*); }
extern "C" V* stub_003e4454(T*, u16) __attribute__((pure));
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) V* stub_003e4454(T* a0, u16 a1) { V* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) P* stub_003ea758(V* a0) { P* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) int stub_003e7cec(T* a0, u8 a1, u8 a2, u8 a3, s8 a4) { int r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4)); return r; }

extern "C" int fn_003eaf54(T* s, u8 kd, u8 sub, u8 c, s8 d) { G1* g = g_014a54b8->k108; if (!g) return 0; void* w = g->k8->k76; if (!w) return 0; if (s->k32 == 3 || s->k32 == 9 || s->k32 == 8) return stub_003e7cec(s, kd, sub, c, d); int r = 0; for (int i = 0; i < s->n; i++) { V* v = stub_003e4454(s, s->k24[i]); if (!v) continue; P* p; if ((u8)(kd - 128) <= 2) p = fn_004675b0(w, v->v4()); else { p = stub_003ea758(v); if (!p) p = fn_00469418(w, v->v4()); } if (!p) continue; if (kd == 80) { if ((u8)(p->k8 - 81) > 2) continue; } else if (p->k8 != kd) continue; u8 m1 = 1; if (sub) m1 = (p->k9 & ~32) == sub; u8 m2 = 1; if (c) { u8 e; if (p->k8 == 82) e = (p->k9 & ~32) == 1 ? 0 : p->k116; else if (p->k8 == 83) e = p->k92; else e = 0; m2 = e == c; } if (m1 && m2) r++; } return r; }