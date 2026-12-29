#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct mem_pool { u32 a, b, c; mem_pool(int id) __asm__("fn_00bc8a30"); }; struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); }; struct S { char pad0[272]; char k272[252]; char k524[9216]; char k9740[10240]; char k19980[4]; char pad19984[5136]; char k25120[4]; char pad25124[20828]; char a19584[4]; char pad45956[5312]; char a14268[4]; char pad51272[400]; char a13864[4]; char pad51676[64]; char a13796[4]; char pad51744[64]; char a13728[4]; char pad51812[44]; char a13680[4]; char pad51860[44]; O* a13632; char pad51908[2976]; O* a10652;  }; char ckS272[__builtin_offsetof(S, k272) == 272 ? 1 : -1]; char ckS524[__builtin_offsetof(S, k524) == 524 ? 1 : -1]; char ckS9740[__builtin_offsetof(S, k9740) == 9740 ? 1 : -1]; char ckS19980[__builtin_offsetof(S, k19980) == 19980 ? 1 : -1]; char ckS25120[__builtin_offsetof(S, k25120) == 25120 ? 1 : -1]; char ckS45952[__builtin_offsetof(S, a19584) == 45952 ? 1 : -1]; char ckS51268[__builtin_offsetof(S, a14268) == 51268 ? 1 : -1]; char ckS51672[__builtin_offsetof(S, a13864) == 51672 ? 1 : -1]; char ckS51740[__builtin_offsetof(S, a13796) == 51740 ? 1 : -1]; char ckS51808[__builtin_offsetof(S, a13728) == 51808 ? 1 : -1]; char ckS51856[__builtin_offsetof(S, a13680) == 51856 ? 1 : -1]; char ckS51904[__builtin_offsetof(S, a13632) == 51904 ? 1 : -1]; char ckS54884[__builtin_offsetof(S, a10652) == 54884 ? 1 : -1];

extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0098a744(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0098a4c8(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00988df0(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00981988(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00981000(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" { void fn_00996724(void*); void fn_009a8f74(void*); void fn_009a61d4(void*); void fn_00c4d30c(O*, mem_pool, O*); void fn_00c4d24c(O*, mem_pool, O*); void fn_00bccfb0(void*); void fn_00bc8a20(S*); void fn_00bcccd0(void*); void fn_00bccd00(void*); void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc80a0"); }
extern "C" void fn_0098a804(S* s) { stub_0098a744(s); stub_0098a4c8(s); stub_00988df0(s); fn_00996724(s->a13680); fn_009a8f74(s->a19584); fn_009a61d4(s->k25120); if (s->a13632) { s->a13632->v3(); fn_00c4d30c(s->a13632, mem_pool(14), s->a13632); s->a13632 = 0; } if (s->a10652) { s->a10652->v3(); fn_00c4d24c(s->a10652, mem_pool(14), s->a10652); s->a10652 = 0; } fn_00bccfb0(s->a14268); fn_00bc8a20(s); fn_00bcccd0(s->a13796); fn_00bcccd0(s->a13864); fn_00bccd00(s->a13728); stub_00981988(s->k272); memset(s->k524, 0, 9216); memset(s->k9740, 0, 10240); stub_00981000(s->k19980); }