#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct S { char p[578368]; u64 z0:36; u64 z1:4; u64 z2:8; u64 zz:16; u32 k; }; struct S2 { char p[578374]; u16 h; }; extern "C" int fn_000fc920(S* s, u8 a, u16 b, u32 c) {  St* p = stub_000f9420(s, 2); if (p) return 0; Q q; __builtin_memset(&q, 0, 20); q.b = b; q.a = c; q.t = 2; q.c = 0; q.d = a; if (!stub_000faf54(s, &q)) return 0; s->z1 = 0; s->k = c; ((S2*)s)->h = b; return 1; }