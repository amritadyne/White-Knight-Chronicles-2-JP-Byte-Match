#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
extern "C" u8 fn_0054bb74(); struct X16 { u8 x[16]; void cl() { __builtin_memset(this, 0, 16); } void cl2() { __builtin_memset(x, 0, 16); } }; extern "C" struct G24 { char p[24]; X16 x; } g_014a6300; extern "C" void fn_001437ec(int); static inline void fn_2(G24* g) { g->x.cl(); } struct S { int k; }; extern "C" int fn_000ff144(S* s) {  St* p = stub_000f9420(s, 29); if (p) return 0;  if (!fn_0054bb74()) return 1; Q q; __builtin_memset(&q, 0, 20); q.c = 0; q.t = 29; if (!stub_000faf54(s, &q)) return 0;  X16* x = (X16*)((char*)&g_014a6300 + 24); x->cl(); fn_001437ec(1); return 1; }