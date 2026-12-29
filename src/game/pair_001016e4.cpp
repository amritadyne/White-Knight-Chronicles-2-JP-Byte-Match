#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct SF { char p[856760]; u64 y0:52, y1:2, y2:1, y3:1; u64 y4:8; }; extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001016ac(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
struct I { u16 h; u32 k; u32 a[46]; }; struct S { char p[716032]; I i; }; extern "C" int fn_001016e4(S* s, I* i) {  if (!i || stub_000f9420(s, 13)) return 0;  Q q; __builtin_memset(&q, 0, 20); q.b = i->h; q.a = i->k; q.c = 0; q.t = 13; if (!stub_000faf54(s, &q)) return 0;  fn_00bc2ee0(&s->i, i, 192); stub_001016ac(s); ((SF*)s)->y3 = 0; return 1; }