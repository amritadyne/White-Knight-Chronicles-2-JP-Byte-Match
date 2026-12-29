#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct SF { char p[856760]; u64 y0:52, y1:2, y2:1, y3:1; u64 y4:8; }; struct SG { char p[856760]; u64 y0:49, y1:3, y2:12; }; struct A1 { u32 a[13]; }; struct S { char p[774400]; A1 a; }; extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000fa8a0(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" int fn_000fb6c8(S* s, A1* i) {  St* p = stub_000f9420(s, 25); if (p) return 0;  Q q; __builtin_memset(&q, 0, 20); q.b = 0; q.a = 0; q.c = 1; q.t = 25; if (!stub_000faf54(s, &q)) return 0; ((SF*)s)->y3 = 0; s->a = *i; stub_000fa8a0((char*)s + 856765); return 0; }