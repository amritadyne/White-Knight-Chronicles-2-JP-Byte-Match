#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
static inline bool bw(bool x) { return x; }
struct W2 { char p[256]; struct HH2* k256; }; struct G1 { char p[8]; W2* k8; int z; u8 b16; }; struct G2 { char pad0[72]; void* k72; char pad76[32]; G1* k108; char pad112[8]; void* k120; void* k124; void* k128; char pad132[12]; void* k144;  }; char ckG272[__builtin_offsetof(G2, k72) == 72 ? 1 : -1]; char ckG2108[__builtin_offsetof(G2, k108) == 108 ? 1 : -1]; char ckG2120[__builtin_offsetof(G2, k120) == 120 ? 1 : -1]; char ckG2124[__builtin_offsetof(G2, k124) == 124 ? 1 : -1]; char ckG2128[__builtin_offsetof(G2, k128) == 128 ? 1 : -1]; char ckG2144[__builtin_offsetof(G2, k144) == 144 ? 1 : -1];
 extern "C" { extern G2* g_014a54b8; }
struct B8 { u8 z0; u8 z:5, b2:1, z2:2; u8 g() { return b2; } }; struct HH2 { u32 z; B8* k4; }; struct K280 { char p[2320]; u32 z:29, b2:1, z2:2; }; struct O28 { char p[280]; K280* k280; char q[364]; u32 b31:1, b30:1, z:30; }; struct K88 { char p[20]; u32 z:30, b1:1, b0:1; }; struct K104 { char p[8]; void* k8; }; struct G3 { char p[28]; O28* k28; char q[8]; void* k40; char r[44]; K88* k88; char t[12]; K104* k104; };
extern "C" { extern G3* g_014fae3c; u8 fn_0041d554(HH2*); u8 fn_0041d530(HH2*); u8 fn_0041d5e4(HH2*); void fn_0068ac30(void*); u8 fn_0041da5c(HH2*); u8 fn_0041da7c(HH2*); u8 fn_0041dca4(HH2*); u8 fn_0041dbe0(HH2*); u8 fn_0041da1c(HH2*); s8 fn_0041da3c(HH2*); void fn_0080dbbc(void*, u8); void fn_0080dee4(void*, s8); void* fn_0054bbc8(); u8 fn_0041d890(HH2*, u32); void fn_005b2358(void*, u32, u8); extern const u32 g_011b49f0[]; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_002ee2c4(void* a0, float a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "f"(a1)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_002ee6d4(void* a0, float a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "f"(a1)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_002ee65c(void* a0, bool a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_002ee694(void* a0, u8 a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }

extern "C" void fn_002ee7d8(void* s) { HH2* h = g_014a54b8->k108->k8->k256; O28* o = g_014fae3c->k28; if (o) { u8 f = fn_0041d554(h); if (o->k280) { if (bw(f)) o->k280->b2 = 1; else o->k280->b2 = 0; } if (fn_0041d530(h) == 0) o->b30 = 0; else o->b30 = 1; } if (fn_0041d5e4(h) && g_014fae3c->k40) fn_0068ac30(g_014fae3c->k40); stub_002ee2c4(s, (float)fn_0041da5c(h) / 10.0f); stub_002ee6d4(s, (float)fn_0041da7c(h) / 10.0f); stub_002ee65c(s, fn_0041dca4(h) != 0); stub_002ee694(s, fn_0041dbe0(h)); if (g_014fae3c->k104) { void* k = g_014fae3c->k104->k8; if (k) { fn_0080dbbc(k, fn_0041da1c(h)); fn_0080dee4(k, fn_0041da3c(h)); } K88* z = g_014fae3c->k88; if (z) { if (h->k4 && bw(h->k4->g())) z->b1 = 1; else z->b1 = 0; } } void* b = fn_0054bbc8(); if (b) { const u32* t = g_011b49f0; u32 v = 5; do { fn_005b2358(b, v, fn_0041d890(h, v)); t++; v = *t; } while (v); } }