#include "wkc2.h"
struct EE { char p[76]; u32 k76; u32 k80; struct X4* k84; char p1[184]; struct R2* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p0[108]; E8* k108; struct S2* k112; }; extern W1* g_014a54b8;
extern "C" void fn_00066af4(S2*, int);
extern "C" u32 fn_00674b8c(u32);
struct S;
extern "C" static void __attribute__((noinline)) stub_005f1854(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005ee8c0(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005ee79c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005ee670(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005ee58c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005ee1ac(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005eced4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_005ee9ec(S* p0, u16 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
struct S { char p[4056]; int k4056, k4060, k4064, k4068, k4072, k4076, k4080, k4084, k4088, k4092, k4096, k4100, k4104; char p1[152]; u32 k4260; char p2[180]; int k4444; char p3[80]; u64 w:38; bool f25:1; u64 z:25; bool fl() const { return f25; } };
extern "C" int fn_005f1aec(S* s) { if (s->fl()) { if (g_014a54b8->k112) fn_00066af4(g_014a54b8->k112, 5); s->f25 = 0; } if (s->k4056 == 1) stub_005f1854(s); if (s->k4064 == 1) stub_005ee8c0(s);
if (s->k4444 == 37) { if (s->k4072 == 1) stub_005ee9ec(s, fn_00674b8c(s->k4260)); } else if (s->k4072 == 1 || s->k4076 == 1) stub_005ee79c(s);
if (s->k4088 == 1) stub_005ee670(s); if (s->k4096 == 1) stub_005ee58c(s); if (s->k4104 == 1 && s->k4444 == 40) stub_005ee1ac(s); stub_005eced4(s); return 0; }
