#include "wkc2.h"
struct SV { int t, v; }; struct C; struct F { u32 id; u8 k, f; }; struct EE { int a, b; int n; F* p; };
struct VE { EE* d; int z; int n; }; struct M { char z[8]; int l8; char z1[12]; VE v; char z2[32]; u32 h; char z3[4]; u8 st; }; struct G { C* c; char z[8]; M* m; };
struct C { virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(char*); int z; char* s; u32 id; u8 k; void ss(char* x) { s = x; } void si(u32 x) { id = x; } void sk(int x) { k = x; } void name(SV* v); void name2(SV* v); static C* make(u32 h); }; struct B { int vt, z; char* s; u32 id; u8 k; };
extern "C" { extern G g_0152ddd8; extern char g_011aff30[]; char* fn_00bca9a0(SV*); int fn_00bc9020(SV*); u32 fn_00bc86f0(void*, const char*, int, int, int, int);
static void* __attribute__((noinline)) stub_0099f8cc(u32 a0, u32 a1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static void __attribute__((noinline)) stub_0099d7d0(M* a0, int a1, int a2) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2)); }
static char* __attribute__((noinline)) stub_0099dfb0(M* a0, const char* a1) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static void __attribute__((noinline)) stub_0099cd80(int* a0, C* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
static void __attribute__((noinline)) stub_0099cca0(C* a0) { __asm__ volatile ("" : : "r"(a0)); }
extern "C" int fn_009a2a00(SV* v) { C* o = (C*)stub_0099f8cc(96, g_0152ddd8.m->h); if (o) { stub_0099cca0(o); stub_0099d7d0(g_0152ddd8.m, 112, 0); char* s = fn_00bca9a0(v); 
o->f2(); B* b = (B*)o; b->s = stub_0099dfb0(g_0152ddd8.m, s); b->id = fn_00bc86f0(g_011aff30, s, 0, -1, 0, 0); b->k = 5; g_0152ddd8.c = o; return 1; } g_0152ddd8.m->st = 4; return 0; } }
