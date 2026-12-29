#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct W2 { char p[260]; void* k260; }; struct G1 { char p[8]; W2* k8; int z; u8 b16; }; struct G2 { char pad0[72]; void* k72; char pad76[32]; G1* k108; char pad112[8]; void* k120; void* k124; void* k128; char pad132[12]; void* k144;  }; char ckG272[__builtin_offsetof(G2, k72) == 72 ? 1 : -1]; char ckG2108[__builtin_offsetof(G2, k108) == 108 ? 1 : -1]; char ckG2120[__builtin_offsetof(G2, k120) == 120 ? 1 : -1]; char ckG2124[__builtin_offsetof(G2, k124) == 124 ? 1 : -1]; char ckG2128[__builtin_offsetof(G2, k128) == 128 ? 1 : -1]; char ckG2144[__builtin_offsetof(G2, k144) == 144 ? 1 : -1];
 extern "C" { extern G2* g_014a54b8; }
struct Sv { int t, v; }; extern "C" void* fn_00bc2f10(void*, const char*, u32); template<int N> struct S { u32 id; char s[N]; }; 
#define SET(q, N) { x->q.s[0] = 0; if (s) { fn_00bc2f10(x->q.s, s, N - 1); x->q.s[N - 1] = 0; } x->q.id = 0; }
 
struct X { char p[644]; S<512> a; u32 z1; S<128> b; u32 z2; S<128> c; S<256> d; S<256> e; S<256> f; S<256> g; }; struct O { char p[128]; X x; };
extern "C" { u32 fn_00041b4c(Sv*); const char* fn_00041bd0(Sv*); O* fn_0040b90c(void*); }
extern "C" int fn_00497328(Sv* a) { u32 id = fn_00041b4c(a++); const char* s = fn_00041bd0(a); O* o = fn_0040b90c(g_014a54b8->k108->k8->k260); int r = 0; if (o) { X* x = &o->x; if (x->a.id == id) { SET(a, 512) } else if (x->b.id == id) { SET(b, 128) } else if (x->c.id == id) { SET(c, 128) } else if (x->d.id == id) { SET(d, 256) } else if (x->e.id == id) { SET(e, 256) } else if (x->f.id == id) { SET(f, 256) } else if (x->g.id == id) { SET(g, 256) } r = 1; }  return r; }