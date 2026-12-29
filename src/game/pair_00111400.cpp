#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct R5 { u32 a; union { u32 b; struct { u16 h4, h6; }; }; u32 c, d, e; void cl() { __builtin_memset(this, 0, 20); } };extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001113a4(void* a0, int a1, void* a2) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1), "r"(a2)); }
static inline int fc(void* s, int k) { R5* p = (R5*)stub_000f9420(s, k); if (p) p->cl(); return 1; }
extern "C" int fn_00111400(void* s, u8 f) { R5* p = (R5*)stub_000f9420(s, 1); if (!p || p->h6 != 6) return 0; if (f) p->h6 = 7; else { stub_001113a4(s, 0, p); p->cl(); } return fc(s, 5); }