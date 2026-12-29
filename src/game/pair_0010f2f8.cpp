#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000facf0(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" { extern int g_014a6300; extern int g_011aff30[]; int fn_000769b4(int*, const char*, int, int, int, int); } struct I { u8 b; char p[3]; char n[4]; u32 a[4]; }; struct I_ { u8 b; char p[3]; int k; u32 a[4]; }; struct S { char p[578812]; I i; char p1[4]; char a[2][20][2688]; char p3[4172]; char m[11440]; char p2[2]; u8 z; }; char ck[__builtin_offsetof(S, m) == 690532 && __builtin_offsetof(S, z) == 701974 ? 1 : -1]; extern "C" int fn_0010f2f8(S* s, I* i) {  if (!i || stub_000f9420(s, 8)) return 0; s->i = *i; if (s->i.b) { if (!((I_*)&s->i)->k) return 0; } else if (!fn_000769b4(g_011aff30, s->i.n, 0, -1, 0, 0)) return 0; Q q; __builtin_memset(&q, 0, 20); q.c = 1; q.d = 0; q.t = 8; if (!stub_000faf54(s, &q)) return 0;  for (u64 j = 0; j < 20; j++) { stub_000facf0(s->a[0][j]); stub_000facf0(s->a[1][j]); } fn_00bc2f30(s->m, 0, 11440); s->z = 0; if (!g_014a6300) g_014a6300 = 0; return 1; }