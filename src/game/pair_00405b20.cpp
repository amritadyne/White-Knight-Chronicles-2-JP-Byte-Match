#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct W2 { char p[76]; void* k76; }; struct G1 { char p[8]; W2* k8; int z; u8 b16; }; struct G2 { char pad0[72]; void* k72; char pad76[32]; G1* k108; char pad112[8]; void* k120; void* k124; void* k128; char pad132[12]; void* k144;  }; char ckG272[__builtin_offsetof(G2, k72) == 72 ? 1 : -1]; char ckG2108[__builtin_offsetof(G2, k108) == 108 ? 1 : -1]; char ckG2120[__builtin_offsetof(G2, k120) == 120 ? 1 : -1]; char ckG2124[__builtin_offsetof(G2, k124) == 124 ? 1 : -1]; char ckG2128[__builtin_offsetof(G2, k128) == 128 ? 1 : -1]; char ckG2144[__builtin_offsetof(G2, k144) == 144 ? 1 : -1];
 extern "C" { extern G2* g_014a54b8; }
struct X { char p[8]; u8 b8; char q[19]; u32 k28; }; struct Y { int z; u32 k4; u8 b8; }; struct A { char p[72]; char k72[36]; char k108[4]; }; struct B { char p[304]; char k304[22]; u16 h326; }; struct S { char p[8]; A* k8; B* k12; }; struct E { u32 a; int b; };
extern "C" { void fn_003e88c0(void*, u32, int, int, int, int); X* fn_00467954(void*, u32, int); Y* fn_004695c8(void*, u32, int); void fn_003e7424(void*, u32, int, int, int); void fn_003e79f4(void*, int, int, int, int, u32*, u32*, int); void* fn_00bc2f30(void*, int, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_003fc1a0(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) int stub_00405900(S* a0, E* a1, int a2) { int r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_003fc494(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

extern "C" int fn_00405b20(S* s) { G1* g = g_014a54b8->k108; if (!g) return 0; W2* w = g->k8; if (!w) return 0; void* m = w->k76; if (!m) return 0; char* p = s->k8->k72; if (!p) return 0; char* q = s->k8->k108; if (!q) return 0; stub_003fc1a0(s); u16 c = s->k12->h326; for (int i = 0; i != c; i++) { u32 a = 0, b = 0; fn_003e79f4(s->k12->k304, 112, 1, 0, i, &a, &b, 1); if (a && b) { X* x = fn_00467954(m, a, 1); if (x && x->k28) { Y* y = fn_004695c8(m, x->k28, 1); if (y && y->b8 == 16) fn_003e7424(p, y->k4, 1, 0, 0); } } } E e[256]; fn_00bc2f30(e, 0, sizeof(e)); int n = stub_00405900(s, e, 256); E* t = e; for (int i = 0; i != n; i++, t++) if (t->a) { fn_003e88c0(q, t->a, t->b, 0, 1, 0); stub_003fc494(s); } return 1; }