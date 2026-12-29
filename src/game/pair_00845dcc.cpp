#include "wkc2.h"
struct S; struct X; struct K76; struct EE { char p[76]; K76* k76; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; extern u8 g_011aff30[]; struct G5 { char p[48]; u32 k48; }; extern G5 g_0150b490;  struct R { char p[12]; char* k12; };
extern "C" static u8 __attribute__((noinline)) stub_0083f91c(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_0083f964(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" u32 fn_00bc86f0(u8*, const char*, int, int, int, int);
extern "C" static u32 __attribute__((noinline)) stub_0083f810(S* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_0083e4d0(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" R* fn_00bc8960(K76*, u32, int);
extern "C" u32 fn_00bc8670(char*, u32, const char*, int);
struct G5x; struct A { const char* n; int t; int i; u32 s; }; extern "C" int fn_00bc8780(char*, X*, A*, int, int, int, int, int);
extern "C" static void __attribute__((noinline)) stub_00844fe8(S* p0, int p1, char* p2, int p3, u32* p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }

extern A g_014a54cc; static inline u32 hs(const char* s) { return fn_00bc86f0(g_011aff30, s, 0, -1, 0, 0); }
struct S { char p[5090]; char b[512]; };
extern "C" int fn_00845dcc(S* s, X* x) { K76* k = g_014a54b8->k108->k8->k76; if (!stub_0083f91c(s)) return 0; int n = stub_0083f964(s); if (n <= 0) return 0; u32 h[2]; h[0] = stub_0083f810(s, hs("sm_fa_word_02")); h[1] = stub_0083f810(s, hs("sm_sta_yn_07")); stub_0083e4d0(s); A q[3]; q[0].n = "TICKET_NAME"; q[0].t = 11; q[0].i = 2; q[0].s = 0; q[1].n = "TICKET_NUM"; q[1].t = 10; q[1].i = 0; q[1].s = n; q[2] = g_014a54cc; R* r = fn_00bc8960(k, g_0150b490.k48, 1); if (r) q[0].s = fn_00bc8670(r->k12, n != 1, "", 0); char* o = s->b; fn_00bc8780(o, x, q, 0, 0, 123, 125, 58); stub_00844fe8(s, 1, s->b, 0, h); return 1; }
