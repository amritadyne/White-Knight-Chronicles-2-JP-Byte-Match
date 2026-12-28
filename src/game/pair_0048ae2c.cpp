#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[236]; u32 a236; char z240[4]; u32 a244; u32 a248; char z252[4]; u32 a256; u32 a260; char z264[4]; u32 a268; u32 a272; char z276[4]; u32 a280; u32 a284; char z288[4]; u32 a292; char z296[132]; u32 a428; char z432[4]; u32 a436; u32 a440; char z444[4]; u32 a448; };
 
extern "C" {

static void* __attribute__((noinline)) stub_00487a48(S* p0, int p1, u32 p2, u32 p3, int p4) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; } static int __attribute__((noinline)) stub_00487a48_2(S* p0, int p1, u32 p2, u32 p3, u8 p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" void* fn_0048ae2c(S* s, int a1, u8 a2) { char* t0; char* t1; char* t2; char* t3; char* t4; char* t5; void* r; r = (void*)((char*)(stub_00487a48(s, (int)(a1), (u32)(s->a248), (u32)(s->a256), 0))); if (!r) r = (void*)((char*)(stub_00487a48(s, (int)(a1), (u32)(s->a260), (u32)(s->a268), 0))); if (!r) r = (void*)((char*)(stub_00487a48(s, (int)(a1), (u32)(s->a272), (u32)(s->a280), 0))); if (!r) r = (void*)((char*)(stub_00487a48(s, (int)(a1), (u32)(s->a284), (u32)(s->a292), 0))); if (!r) r = (void*)((char*)(stub_00487a48(s, (int)(a1), (u32)(s->a428), (u32)(s->a436), 0))); if (!r) r = (void*)((char*)(stub_00487a48(s, (int)(a1), (u32)(s->a440), (u32)(s->a448), 0))); if (!r) r = (void*)((void*)(stub_00487a48_2(s, (int)(a1), (u32)(s->a236), (u32)(s->a244), a2))); return r; }
}
