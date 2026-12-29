#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct K8_ { char p[284]; void* k284; }; struct K108 { char p[8]; K8_* k8; }; struct GA { char p[108]; K108* k108; char p1[20]; void* k132; char p2[28]; void* k164; }; extern "C" GA* g_014a54b8; extern "C" void fn_000c09dc(void*, u16, u32, int, u32, int); struct T188 { char p[188]; u32 k; }; extern "C" T188* fn_003f4c3c(void*); struct S { char p[774212]; u32 v; }; extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000f9cc0(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

static inline void er(void* s, St* p, int c) { fn_000c09dc(s, p->h4, p->k0, 0, c, 5); stub_000f9cc0(s); }
extern "C" void fn_000fe42c(S* s, int a, int c) { St* p = stub_000f9420(s, 12); if (p) { if (a == 1) { T188* t = fn_003f4c3c(g_014a54b8->k108->k8->k284); p->h6 = 5; t->k = s->v; } else er(s, p, c); } else er(s, p, 4422); }