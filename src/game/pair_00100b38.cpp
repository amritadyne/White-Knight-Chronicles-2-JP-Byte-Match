#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
struct GE { int k; }; extern "C" GE g_014a6300; GE g_014a6300;
struct Pp { u32 k0; u16 h4, h6; int k8; float f12; };
struct E572 { u32 k0, k4; char id[64]; char pw[32]; char c104[256]; u32 k360, k364, k368, k372; u32 k376[9]; u32 k412; char pz[156]; };
struct K8 { char p[40]; void* k40; char p1[216]; void* k260; char p2[20]; void* k284; }; struct K108 { int p[2]; K8* k8; };
struct G { char p[108]; K108* k108; char p1[20]; int* k132; char p2[8]; void* k144; }; extern "C" G* g_014a54b8;

struct T { int d;  }; char ckT0[__builtin_offsetof(T, d) == 0 ? 1 : -1];
struct S { char pad0[774392]; int a0; signed char a1;  }; char ckS774392[__builtin_offsetof(S, a0) == 774392 ? 1 : -1]; char ckS774396[__builtin_offsetof(S, a1) == 774396 ? 1 : -1];

extern "C" { void fn_000c09dc(void*, u16, u32, int, u32, int); extern int g_011aff30; void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); char* fn_00bc2f10(char*, const char*, u32); u32 fn_000769b4(void*, const char*, int, int, int, int); int fn_00bc2fc0(const char*, const char*); void fn_001448d8(int); }
#define NI __attribute__((noinline))
extern "C" NI void stub_0010312c(S* s) { __asm__("":::"memory"); }
static inline void er(S* s, int e) { if (!g_014a6300.k) g_014a6300.k = e; stub_0010312c(s); }
extern "C" { NI void stub_000f9eec(S* s, int a) { __asm__("":::"memory"); } }
extern "C" int fn_00100b38(S* s, Pp* p) { switch (s->a1) { case 0: case 6: case 7: return 1; case 1: p->f12 = 0; return 0; case 4: case 5: if (p->f12 > 15.0f) { stub_000f9eec(s, 7); fn_001448d8(s->a0); s->a0 = -1; return 1; } return 0; } return 0; }