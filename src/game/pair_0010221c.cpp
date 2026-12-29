#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0010204c(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" { void fn_0010697c(); void fn_0011028c(); } struct F64 { u64 f; }; struct OB_ { char p[43376]; void (*b)(); void (*a)(); }; struct S { char p[578772]; int k0; char p1[24]; int k2, k3; u8 b4; char p5[272731]; int k5, k6; u8 z; u8 b7; char p7[4462]; OB_* o; char p8[744]; u64 y0:52, y10:1, y10b:1, y9:1, y6:3, y4:1, y4b:1, y1:4; };
char ck1[__builtin_offsetof(S, k2) == 578800 && __builtin_offsetof(S, k5) == 851540 && __builtin_offsetof(S, b7) == 851549 && __builtin_offsetof(S, o) == 856012 ? 1 : -1]; template <class A_, class B_> static inline void stc_(A_& d, B_ v) { d = v; }
extern "C" int fn_0010221c(S* s, int a) {  St* p = stub_000f9420(s, 10); if (p) return 0;  Q q; __builtin_memset(&q, 0, 20); q.d = 0; q.c = a == 0; q.t = 10; if (!stub_000faf54(s, &q)) return 0; s->o-> b = fn_0011028c;  s->o->a = fn_0010697c; stub_0010204c(s); s->b7 = 0; s->k0 = 0; s->y9 = 0; s->b4 = 0; s->k2 = a * 60000; s->k3 = a * 60000; s->y10b = 0; s->k6 = 0; s->y10 = 0; s->y4b = 0; s->k5 = 0; s->y4 = 0; return 1; }