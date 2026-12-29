#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct I { u16 h0; u32 k4, k8; }; struct S { char p[774216]; I i; }; extern "C" int fn_000fb8b4(S* s, I* i) {  St* p = stub_000f9420(s, 20); if (!i || p) return 0; Q q; __builtin_memset(&q, 0, 20); q.b = i->h0; q.a = i->k4; q.c = 0; q.t = 20; if (!stub_000faf54(s, &q)) return 0; s->i = *i; return 1; }