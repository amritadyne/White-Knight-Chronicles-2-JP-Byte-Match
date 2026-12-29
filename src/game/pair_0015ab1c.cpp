#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct mem_pool { u32 a, b, c; mem_pool(int) __asm__("fn_0002b48c"); }; void* operator new(__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002baf8"); void* operator new[](__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002ba04");
struct K { void* k0; u32 k4; }; struct G3 { u32 z; void* k4; }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(int); char p[45]; s8 z49; u16 z5; void* k52; void* k56; K* k60; u16 z6; u8 k66, z7; u32 k68; u32 k72[19]; char q[232]; void* k380; u8 k384; void* k388; void* k392; char r[224]; char k620[396]; char k1016[4]; char k1020[4]; };
extern "C" { extern G3* g_014fae3c; void** fn_0016820c(void*, u32); void fn_00be88dc(void*); void fn_0020ba30(void*); void fn_00be86e4(void*, mem_pool, void*); void fn_00be8660(void*, mem_pool, void*, u8); void fn_002ac4ac(void*); void fn_00be878c(void*, mem_pool, void*); void fn_00be8928(void*); void fn_001b64dc(void*); void fn_00be8834(void*, mem_pool, void*); void fn_001aa058(void*); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0015a994(S* a0, int a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00157450(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_001575bc(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

#define ID s->z49
extern "C" void fn_0015ab1c(S* s) { stub_0015a994(s, 1); if (s->k60 && s->k66 <= 7 && g_014fae3c->k4) { void** v = fn_0016820c(g_014fae3c->k4, s->k60->k4); if (v) { s->k60 = (K*)*v; s->v18(1); } } fn_00be88dc(s->k1016); fn_00be88dc(s->k1020); stub_00157450(s); stub_001575bc(s); if (s->k56) { fn_0020ba30(s->k56); fn_00be86e4(s->k56, mem_pool(ID), s->k56); s->k56 = 0; } if (s->k380) { fn_00be8660(s->k380, mem_pool(ID), s->k380, s->k384); s->k380 = 0; s->k384 = 0; } if (s->k388) { fn_002ac4ac(s->k388); fn_00be878c(s->k388, mem_pool(ID), s->k388); s->k388 = 0; if (s->k392) { fn_002ac4ac(s->k392); fn_00be878c(s->k392, mem_pool(ID), s->k392); s->k392 = 0; } } fn_00be8928(&s->k68); for (u32 i = 0; i != 19; i++) fn_00be8928(&s->k72[i]); if (s->k52) { fn_001b64dc(s->k52); fn_00be8834(s->k52, mem_pool(ID), s->k52); s->k52 = 0; } fn_001aa058(s->k620); }