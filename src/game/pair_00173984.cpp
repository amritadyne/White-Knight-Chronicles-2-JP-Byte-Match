#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); char p[48]; virtual void v6(); virtual void v7(); virtual void v8(); void* k52; }; struct N { O* k0; N* k4; char p[24]; u16 h32, h34; }; static inline bool bw(bool x) { return x; } struct Cx { u32 k0; char p[8]; float f12; }; struct S { s8 p[4164]; s16 h4164; char q[78]; N* k4244; u32 k4248; char r[20]; int k4272; char t[34]; s16 h4310; char u[8]; u32 a:20, b11:1, c:11; u8 g() const { return b11; } char v[404]; char k4728[5228]; void* k9956; }; struct G3 { void* k0; };
extern "C" { extern G3* g_014fae3c; void fn_001c3de8(); void fn_002ad9a4(void*, float); void fn_001d06c4(void*, float); void fn_00030cc4(u32, u32, int, int); u32 fn_0002b45c(int); u8 fn_00158474(O*); void fn_00165ef4(); u8 fn_002f9e00(void*); void fn_0002cecc(int); void fn_001fabb4(void*); void fn_001fe9e0(void*); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00172878(S* a0, Cx* a1) { __asm__ __volatile__("" : : "r"(a0), "r"(a1)); fn_00bc3c80(0); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00165030(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001659a0(S* a0, N* a1, void* a2, int a3) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001650f4(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001732bc(S* a0, Cx* a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0016f508(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001717c4(S* a0) { __asm__ __volatile__("" : : "r"(a0)); fn_00bc3c80(0); }

static inline bool pr(N* n) { u16 h = n->h32; bool x = h & 0x1000, y = h & 0x800; return !x && (y || n->h34 == 0 || (h & 0x80)); }
extern "C" void fn_00173984(S* s, Cx* c) { fn_001c3de8(); fn_002ad9a4(s->k9956, c->f12); fn_001d06c4(s->k4728, c->f12); if (bw(!s->h4164)) { char* q = (char*)s + 4324; fn_001fabb4(q); fn_001fe9e0(q); } s->k4272 = 0; s->k4248 = 0; s->h4310 = 0; stub_00172878(s, c); fn_00030cc4(fn_0002b45c(12), 0x10000000, 0, 0); fn_00030cc4(fn_0002b45c(12), 0x10000000, 0, 0); if (s->g()) { fn_0002cecc(9); s->b11 = 0; } stub_00165030(s); if (c->k0 != 1) { for (N* n = s->k4244; n; n = n->k4) { if (!(n->h32 & 16)) { O* o = n->k0; if (o->k52) { o->v8(); if (fn_00158474(o)) { if (pr(n)) stub_001659a0(s, n, (void*)fn_00165ef4, 1); } } } } } stub_001650f4(s); stub_001732bc(s, c); stub_0016f508(s); if (fn_002f9e00(g_014fae3c->k0) && c->k0 != 1) stub_001717c4(s); }