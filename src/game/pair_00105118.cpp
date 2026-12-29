#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0010312c(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" int g_014a6300; static inline void er(int e, void* s) { if (!g_014a6300) g_014a6300 = e; stub_0010312c(s); } struct I { u16 h; u32 k; }; extern "C" int fn_00105118(void* s, I* i) { St* p = stub_000f9420(s, 19); if (!i || p) { if (!g_014a6300) g_014a6300 = 4101; stub_0010312c(s); return 0; } Q q; __builtin_memset(&q, 0, 20); q.b = i->h; q.a = i->k; q.c = 1; q.t = 19; if (!stub_000faf54(s, &q)) { if (!g_014a6300) g_014a6300 = 4100; stub_0010312c(s); return 0; } return 1; }