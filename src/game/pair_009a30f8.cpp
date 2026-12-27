#include "wkc2.h"
struct SV { int t, v; }; struct C; struct F { u32 id; u8 k, f; }; struct EE { int a, b; int n; F* p; };
struct VE { EE* d; int z; int n; }; struct M { char z[8]; int l8; char z1[12]; VE v; char z2[32]; u32 h; char z3[4]; u8 st; }; struct G { C* c; char z[8]; M* m; };
struct C { virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(char*); int z; char* s; u32 id; u8 k; };
extern "C" { extern G g_0152ddd8; extern char g_011aff30[]; char* fn_00bca9a0(SV*); int fn_00bc9020(SV*); u32 fn_00bc86f0(void*, const char*, int, int, int, int);
static void* __attribute__((noinline)) stub_0099f8cc(u32 a0, u32 a1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static void __attribute__((noinline)) stub_0099d7d0(M* a0, int a1, int a2) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2)); }
static char* __attribute__((noinline)) stub_0099dfb0(M* a0, const char* a1) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static void __attribute__((noinline)) stub_0099cd80(int* a0, C* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
extern "C" int fn_009a30f8(SV* v, int n) { M* m = g_0152ddd8.m; VE* q = &m->v; EE* e = &q->d[q->n]; if (!e) { m->st = 11; return 0; } F* f = &e->p[e->n]; if (!f) { m->st = 11; return 0; }
char* s = fn_00bca9a0(v); int b = 0; if (n > 1) b = fn_00bc9020(v + 1); u32 id = fn_00bc86f0(g_011aff30, s, 0, -1, 0, 0); f->f = b; f->k = 3; f->id = id; e->n++; return 1; } }
