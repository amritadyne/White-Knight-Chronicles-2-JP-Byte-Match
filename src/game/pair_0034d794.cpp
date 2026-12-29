#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct Sv { u32 t, v; };
extern "C" { extern int g_011aff30; int fn_000769b4(void*, const char*, int, int, int, int); }
static inline bool bw(bool x) { return x; }
struct W2 { char p[260]; void* k260; }; struct G1 { char p[8]; W2* k8; }; struct G2 { char pad0[72]; void* k72; char pad76[32]; G1* k108; char pad112[8]; void* k120; void* k124; void* k128; char pad132[12]; void* k144;  }; char ckG272[__builtin_offsetof(G2, k72) == 72 ? 1 : -1]; char ckG2108[__builtin_offsetof(G2, k108) == 108 ? 1 : -1]; char ckG2120[__builtin_offsetof(G2, k120) == 120 ? 1 : -1]; char ckG2124[__builtin_offsetof(G2, k124) == 124 ? 1 : -1]; char ckG2128[__builtin_offsetof(G2, k128) == 128 ? 1 : -1]; char ckG2144[__builtin_offsetof(G2, k144) == 144 ? 1 : -1];
 extern "C" { extern G2* g_014a54b8; }
struct GG { void* k0; }; struct O { char p[112]; float f112, f116, f120; u32 k124; };
extern "C" { extern GG* g_014fae3c; u8 fn_002e37e0(void*); O* fn_0040b90c(void*); int fn_0003f9e4(Sv*); const char* fn_0003faac(Sv*); float fn_0003fa18(Sv*); int fn_0040de98(O*, u32, u32); u32 fn_000be218(void*, int); void fn_000be528(void*, int, u32, int, int, int, int); }
static inline u32 rd(Sv*& a) { if (a->t == 2) { const char* s = fn_0003faac(a); a++; return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); } u32 v = fn_0003f9e4(a); a++; return v; }
extern "C" int fn_0034d794(Sv* a, int n) { if (fn_002e37e0(g_014fae3c->k0)) return 1; if (n > 1) { W2* w = g_014a54b8->k108->k8; if (w) { void* m = w->k260; if (m) { O* o = fn_0040b90c(m); if (o) { u32 x = rd(a); u32 y = rd(a); float p = 0, q = 0, r = 0; if (n > 4) { p = fn_0003fa18(a++); q = fn_0003fa18(a++); r = fn_0003fa18(a++); } union { float f; u32 u; } c; c.u = 0; if (n > 5) c.f = fn_0003fa18(a); fn_0040de98(o, x, y); o->f112 = p; o->f116 = q; o->f120 = r; o->k124 = c.u; void* t = g_014a54b8->k72; fn_000be528(t, 0, fn_000be218(t, 2), 10303, 0, 0, 5); return 1; } } } } return 0; }