#include "wkc2.h"
struct GM { char p[112]; void* p112; }; struct S { char f0[561]; bool b561, b562, b563; u16 h564; bool b566; char f1[4441]; int k5008; char f2[7916]; bool b12928, b12929; char f3[142]; bool b13072, b13073, b13074, b13075; char f4[1036]; char q14112[4]; char f5[1075]; bool b15191, b15192, b93, b15194, b15195, b15196; char f6[803]; bool b16000, b16001, b16002, b16003; char f7[160]; bool b16164, b16165, b16166, b16167; }; extern "C" { extern GM* g_014a54b8; void fn_006a8d68(void*); void fn_00066af4(void*, int); }
extern "C" static void __attribute__((noinline)) stub_006b10d8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006ce0bc(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006cdf34(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006cddac(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006cfa68(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006cf52c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006d05dc(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006d04b0(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006d0234(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006b1438(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006ce32c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006ca7ec(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006ca87c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006ca384(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006caad8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006caa48(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006d0784(S* p0, u16 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_006d088c(S* s) { if (s->k5008 == 1) { if (s->b566) stub_006ca87c(s); else if (s->b13073) stub_006ca7ec(s); else if (s->b16001) stub_006caad8(s); else if (s->b16165) stub_006caa48(s); else if (!s->b563) stub_006ca384(s); }
bool l = 0; if (s->b563) { if (!s->b15194) { if (s->b15196) s->b15196 = 0; else { fn_00066af4(g_014a54b8->p112, 1); s->b15194 = 1; l = 1; } } }
if (s->b15192 && !l) { if (!s->b563) s->b563 = 1; else { stub_006ce32c(s); s->b563 = 0; s->b15194 = 0; } } stub_006b10d8(s); if (s->b12928) stub_006ce0bc(s);
bool a = 0; if (s->b13074) { a = 1; stub_006cdf34(s); } bool b = 0; if (s->b16002) { b = 1; stub_006cddac(s); } bool c = 0; if (s->b16166) { stub_006cfa68(s); c = 1; }
if (a || b || c) if (s->b13075 && s->b16003 && s->b16167) s->k5008 = 2;
if (s->b15191) stub_006cf52c(s); if (s->b561) stub_006d0784(s, s->h564); if (s->b12929) stub_006d05dc(s); if (s->b13072) stub_006d04b0(s); if (s->b16000) stub_006d0234(s); if (s->b16164) stub_006b1438(s); if (s->b15195) fn_006a8d68(s->q14112); return 1; }
