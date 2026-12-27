#include "wkc2.h"
struct S { char p[32]; int k; };extern "C" { static void __attribute__((noinline)) stub_003e8580(void* p0, void* p1, int p2, void* p3, u8 p4, u8 p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); } } 
extern "C" { static void __attribute__((noinline)) stub_003e76b8(void* p0, void* p1, int p2, void* p3, u8 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } } 
extern "C" void fn_003e895c(S* s, void* a, int b, void* c, u8 d) { if (s->k == 3 || s->k == 9 || s->k == 8) stub_003e8580(s, a, b, c, 1, d); else stub_003e76b8(s, a, b, c, d); }
