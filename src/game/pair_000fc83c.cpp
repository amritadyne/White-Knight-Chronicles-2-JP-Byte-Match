#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }
struct Q { union { u32 a; }; union { u16 b; }; u16 c; u32 d; u32 e; union { s8 t; u32 w; }; }; struct St { u32 k0; u16 h4; u16 h6; int k8; float f12; void* k16; };
extern "C" { void* fn_00bc2ee0(void*, const void*, u32); int fn_00bc2f30(void*, int, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, u32 a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) s8 stub_000faf54(void* a0, Q* a1) { u8 r; __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; fn_00bc3c80(0); }
static inline u8 fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct S { u8 p[856008]; void* k; }; extern "C" int fn_000fc83c(S* s, u32 c, s16 b, void* a) {  St* p = stub_000f9420(s, 3); Q q; if (p || !s->k) return 0; __builtin_memset(&q, 0, 20); q.c = 0; q.b = b; q.t = 3; q.d = c; stc_(q.a, a); if (!stub_000faf54(s, &q)) return 0;  return 1; }