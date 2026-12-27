#include "wkc2.h"
#include "wkc2.h"
struct E { u8 on; char z[487]; }; struct S { E e[40]; };
extern "C" { static E* __attribute__((noinline)) stub_002913d4(S* p0, void* p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00290f54(E* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_00291288(E* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_002913f0(S* s, void* k) { E* p = stub_002913d4(s, k); if (p) stub_00290f54(p); for (u32 i = 0; i < 40; i++) if (s->e[i].on) stub_00291288(&s->e[i], k); }
