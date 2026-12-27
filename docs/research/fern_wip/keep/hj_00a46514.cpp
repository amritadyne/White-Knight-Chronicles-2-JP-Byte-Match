#include "wkc2.h"
struct Bg { char z[4]; u8 m_4; }; struct St; extern "C" int fn_00a4163c(St*, void*);
extern "C" int fn_00a41278(St*, void*, u32);
static int __attribute__((noinline)) stub_00a4635c(St*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a46304(St*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(St* s, char* p) { fn_00a4163c(s, p); fn_00a4163c(s, p + 4); fn_00a4163c(s, p + 8); fn_00a4163c(s, p + 12); fn_00a4163c(s, p + 16); fn_00a4163c(s, p + 20); fn_00a41278(s, p + 24, 72); u32 r = stub_00a4635c(s, p + 96); if (r) return r; fn_00a4163c(s, p + 112); r = stub_00a46304(s, p + 116); if (r) return r; fn_00a41278(s, p + 124, 32); fn_00a4163c(s, p + 156); return 0; }
// as ._Z1fP2StPc 00a46514
