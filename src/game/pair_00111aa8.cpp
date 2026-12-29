#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct K8_ { char p[284]; void* k284; }; struct K108 { char p[8]; K8_* k8; }; struct GA { char p[108]; K108* k108; char p1[20]; void* k132; char p2[28]; void* k164; }; extern "C" GA* g_014a54b8; struct S { char p[840088]; u32 a; }; struct S1 { char p[851536]; u8 a, b, c; }; struct S2 { char p[578796]; u8 b; }; struct SF { char p[856760]; u64 y0:52, y1:2, y2:1, y3:1; u64 y4:8; }; extern "C" { void* fn_003f4c3c(void*); void* fn_003f4c58(void*); } extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001016ac(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000fa968(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" int fn_00111aa8(S* s, u32 v) {  St* p = stub_000f9420(s, 28); if (p) return 0;  Q q; __builtin_memset(&q, 0, 20); q.a = 0; q.b = 0; q.c = 1; q.d = 0; q.t = 28; if (!stub_000faf54(s, &q)) return 0;  s->a = v; ((S1*)s)->a = 1; stub_001016ac(s); ((SF*)s)->y3 = 0; void* k = g_014a54b8->k108->k8->k284; void* a = fn_003f4c3c(k); void* b = fn_003f4c58(k); ((S1*)s)->b = 0; fn_00bc2f30(a, 0, 232); fn_00bc2f30(b, 0, 120); ((S1*)s)->c = 0; ((S2*)s)->b = 1; stub_000fa968(s); return 1; }