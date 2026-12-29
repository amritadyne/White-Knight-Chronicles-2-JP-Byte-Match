#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct W2 { char p[180]; struct TB* k180; }; struct G1 { char p[8]; W2* k8; int z; u8 b16; }; struct G2 { char pad0[72]; void* k72; char pad76[32]; G1* k108; char pad112[8]; void* k120; void* k124; void* k128; char pad132[12]; void* k144;  }; char ckG272[__builtin_offsetof(G2, k72) == 72 ? 1 : -1]; char ckG2108[__builtin_offsetof(G2, k108) == 108 ? 1 : -1]; char ckG2120[__builtin_offsetof(G2, k120) == 120 ? 1 : -1]; char ckG2124[__builtin_offsetof(G2, k124) == 124 ? 1 : -1]; char ckG2128[__builtin_offsetof(G2, k128) == 128 ? 1 : -1]; char ckG2144[__builtin_offsetof(G2, k144) == 144 ? 1 : -1];
 extern "C" { extern G2* g_014a54b8; }
struct CT { char p[72]; CT() __asm__("fn_0003dd04"); }; struct R { s16 h0, h2; u16 h4; s16 h6; const char* k8; u32 k12[4]; }; struct TB { char p[20]; int k20; }; struct Z { u8 z; s8 b1; u8 b2; }; struct S { int z; char* k4; };
extern "C" { extern const char* g_01429064[]; void* fn_00bc2f30(void*, int, u32); R* fn_00445644(TB*, u16); void fn_0003dd04(void*); u8 fn_0003f364(void*, const char*, const char**); u8 fn_0003dda0(void*, int); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_003ca6e8(S* a0) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) Z* stub_003ca464(S* a0, u16 a1) { Z* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_003ca610(S* a0, u32 a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_003cd400(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

extern "C" int fn_003cdb50(S* s, int f) { G1* g = g_014a54b8->k108; if (!g) return 0; W2* w = g->k8; if (!w) return 0; TB* t = w->k180; if (!t) return 0; if (stub_003ca6e8(s)) return 0; if (f) stub_003cd400(s); fn_00bc2f30(s->k4 + 6912, 0, 2048); int n = t->k20; char v[528]; for (int i = 0; i != n; i++) { R* r = fn_00445644(t, i); if (!r) continue; if (r->k8) { fn_0003dd04(v); u8 ok = fn_0003f364(v, r->k8, g_01429064); if (!fn_0003dda0(v, 0)) continue; if (!ok) continue; } u8 a, b; a = 0; Z* z = stub_003ca464(s, r->h0); if (z && z->b2 && z->b1 >= r->h2) a = 1; b = 1; if (r->h4) { z = stub_003ca464(s, r->h4); if (!(z && z->b2 && z->b1 >= r->h6)) b = 0; } if (!a) continue; if (!b) continue; for (int j = 0; j != 4; j++) stub_003ca610(s, r->k12[j]); } return 1; }