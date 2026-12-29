#include "wkc2.h"
struct T { char p[3078]; u8 b3078; }; struct S { u32 k0; void* k4; char p[32]; void* k40; char q[16]; void* k60; char r[200]; void* k264; char w[116]; T k384; u8 z; int k3464; };
extern "C" static void __attribute__((noinline)) stub_00386370(T* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0037cbf8(T* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_00383d90(T* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_003d7530(void*);
extern "C" void fn_00495114(void*);
extern "C" void fn_004b4020(void*);
extern "C" void fn_00362310(void*);
extern "C" void fn_0036359c(void*);
extern "C" void fn_003635cc(void*);
extern u8 g_0152df46;
extern "C" int fn_00388904(S* s, int, u8* o) { *o = 0; int r = 1; switch (s->k3464) { case 20: stub_00386370(&s->k384); if (s->k384.b3078) s->k3464 += 10; else r = 0; break; case 40: stub_00386370(&s->k384); if (s->k384.b3078) s->k3464 += 10; else r = 0; break; case 30: stub_0037cbf8(&s->k384, 1); stub_00383d90(&s->k384, 3030); stub_00383d90(&s->k384, 6040); s->k3464 += 10; break; case 10: stub_0037cbf8(&s->k384, 1); stub_00383d90(&s->k384, 6010); stub_00383d90(&s->k384, 6020); stub_00383d90(&s->k384, 3020); stub_00383d90(&s->k384, 3050); s->k3464 += 10; break; case 50: fn_00495114(s->k40); fn_004b4020(s->k60); fn_00362310(s->k4); fn_0036359c(s->k4); fn_003635cc(s->k4); s->k3464 += 10; *o = 1; r = 0; break; default: *o = 1; break; } return r;  }
