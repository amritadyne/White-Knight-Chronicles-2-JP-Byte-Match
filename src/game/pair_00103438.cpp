#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct T188 { char p[188]; u32 k; }; struct E120 { char p[118]; u16 h; }; struct K8_ { char p[260]; void* k260; char p1[20]; void* k284; }; struct K108 { char p[8]; K8_* k8; }; struct GA { char p[108]; K108* k108; char p1[20]; void* k132; char p2[8]; void* k144; char p3[16]; void* k164; }; extern "C" GA* g_014a54b8; extern "C" int g_014a6300; extern "C" { int fn_000c09dc(void*, u16, u32, int, u32, int); T188* fn_003f4c3c(void*); E120* fn_003f49ac(void*); } extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0010312c(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000f9bec(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_000fdb60(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" { void fn_001242c0(void*, int, int, int); void fn_00124104(void*, int, int, int); } struct S { char p[774212]; u32 v; }; struct S2 { char p[856012]; void* v; };
static inline bool bw_(bool x) { return x; } static inline void dn(void* s, St* p, int r) { fn_000c09dc(s, p->h4, p->k0, r, 0, 5); } static inline void dm(void* s, St* p, int r, u32 e) { fn_000c09dc(s, p->h4, p->k0, r, e, 5); } static inline void er(int e, void* s) { if (!g_014a6300) g_014a6300 = e; stub_0010312c(s); } extern "C" void fn_00103438(S* s, int a, u32 e) { St* p = stub_000f9420(s, 19); if (p) { if (a == 1) { fn_003f4c3c(g_014a54b8->k108->k8->k284)->k = s->v; stub_000fdb60(s); dn(s, p, 1); fn_001242c0(((S2*)s)->v, 0, 0, 0); fn_00124104(((S2*)s)->v, 0, 0, 0); } else { fn_000c09dc(s, p->h4, p->k0, 0, e, 5); if (!e) { if (!g_014a6300) g_014a6300 = 4302; } else if (!g_014a6300) g_014a6300 = e; stub_0010312c(s); } } stub_000f9bec(s); }