#include "wkc2.h"
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0068ec40(void* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u32 stub_0068a704(void* a0) { u32 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0068b408(void* a0, int a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }
struct mem_pool { u32 a, b, c; mem_pool(int id) __asm__("fn_0002b48c"); }; 
struct V0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(int, int, int, int); }; struct T1 : V0 { char q[96]; T1() __asm__("fn_000db978"); };
struct B2 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); u32 k4; B2() __asm__("fn_000c3844"); ~B2() __asm__("fn_000c3960"); }; struct T2 : B2 { char q[164]; T2() { stub_0068ec40(q); } virtual void v0(); };
extern "C" { void* fn_0002baf8(u32, mem_pool) throw(); void fn_00046128(void*); void fn_000c005c(void*, const char*, int); }
void* operator new(__SIZE_TYPE__ n, mem_pool p) throw() __asm__("fn_0002baf8");
struct S { char q[4280]; T1* k4280; T2* k4284; u32 k4288, k4292, k4296, k4300, k4304; char r[8]; u32 k4316; char r1[12]; u16 h4332; u16 zz; u32 k4336; bool b4340, b4341; char r2[6]; u32 k4348, k4352; bool b4356, b4357, b4358, b4359; u32 k4360, k4364; };
extern "C" int fn_0068ed54(S* s) { s->k4364 = 0; fn_00046128((char*)s + 272); T1* p = new (mem_pool(14)) T1; s->k4280 = p; p->v7(256, 256, 1, 0); T2* z = new (mem_pool(14)) T2; s->k4284 = z; if (!z) return 0; ((B2*)z)->v7(); s->h4332 = 0; s->k4288 = 0; s->k4292 = 0; s->k4296 = 0; s->b4341 = 1; s->k4336 = stub_0068a704(s); stub_0068b408(s, 0); s->b4340 = 0; s->k4348 = 0; s->k4352 = 0; s->b4356 = 0; s->b4357 = 0; s->b4359 = 0; s->k4300 = 0; s->k4304 = 0; s->b4341 = 1; s->b4358 = 0; s->k4316 = 0; fn_000c005c(s, "BattleMenu", 22); return 0; }