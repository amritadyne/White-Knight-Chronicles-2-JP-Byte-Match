#include "wkc2.h"
struct St; extern "C" int fn_00a4163c(St*, void*);
extern "C" int fn_00a41278(St*, void*, u32);
static u32 __attribute__((noinline)) stub_00a4635c(St*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a46304(St*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline u32 r1(St* s, void* p) { return stub_00a4635c(s, p); }
static inline u32 r2(St* s, void* p) { return stub_00a46304(s, p); }
u32 f(St* s, char* p) { fn_00a4163c(s, p); fn_00a4163c(s, p + 4); fn_00a4163c(s, p + 8); fn_00a4163c(s, p + 12); fn_00a4163c(s, p + 16); fn_00a4163c(s, p + 20); fn_00a41278(s, p + 24, 72); u32 r = 0; u32 e = stub_00a4635c(s, p + 96); r = e; if (e == 0) { fn_00a4163c(s, p + 112); e = stub_00a46304(s, p + 116); r = e; if (e == 0) { fn_00a41278(s, p + 124, 32); fn_00a4163c(s, p + 156); } } return r; }
// as ._Z1fP2StPc 00a46514
