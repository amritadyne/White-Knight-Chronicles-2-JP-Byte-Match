#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct S; struct mem_pool { u32 a, b, c; mem_pool(int) __asm__("fn_00bc8a30"); }; void* operator new(__SIZE_TYPE__, mem_pool) throw() __asm__("fn_00bc8aa0");
struct A0 { char p[36]; S* k36; char q[184]; A0() __asm__("fn_008bd57c"); };
struct A1 { char p[36]; S* k36; char q[140]; A1() __asm__("fn_008bd664"); };
struct A2 { char p[36]; S* k36; char q[372]; A2() __asm__("fn_008b8a14"); };
struct A3 { char p[36]; S* k36; char q[156]; A3() __asm__("fn_008b6ccc"); };
struct A4 { char p[36]; S* k36; char q[576]; A4() __asm__("fn_008b3e0c"); };
struct U { int z; u32 k4; }; struct S { char p[280]; char k280[4060]; A0* k4340; A1* k4344; A2* k4348; A3* k4352; A4* k4356; int k4360, k4364, k4368, k4372, k4376, k4380; };
extern "C" { int fn_00bc8ab0(void*, void*); U* fn_00bc8a10(void*, int); void fn_00bc80e0(void*, u32, int); }
extern "C" int fn_008ae26c(S* s) { A0* a = new(mem_pool(14)) A0; s->k4340 = a; a->k36 = s; s->k4380 = s->k4360 = fn_00bc8ab0(s->k280, a); A1* b = new(mem_pool(14)) A1; s->k4344 = b; b->k36 = s; s->k4364 = fn_00bc8ab0(s->k280, b); A2* c = new(mem_pool(14)) A2; s->k4348 = c; c->k36 = s; s->k4368 = fn_00bc8ab0(s->k280, c); A3* d = new(mem_pool(14)) A3; s->k4352 = d; d->k36 = s; s->k4372 = fn_00bc8ab0(s->k280, d); A4* e = new(mem_pool(14)) A4; s->k4356 = e; e->k36 = s; s->k4376 = fn_00bc8ab0(s->k280, e); fn_00bc80e0(s->k280, fn_00bc8a10(s->k280, s->k4368)->k4, 0); return 0; }