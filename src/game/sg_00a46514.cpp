#include "wkc2.h"
struct St_00a46514; extern "C" int fn_00a4163c(St_00a46514*, void*);
extern "C" int fn_00a41278(St_00a46514*, void*, u32);
extern "C" { static u32 __attribute__((noinline)) stub_00a4635c(St_00a46514*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a46304(St_00a46514*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
static inline u32 r1(St_00a46514* s, void* p) { return stub_00a4635c(s, p); }
static inline u32 r2(St_00a46514* s, void* p) { return stub_00a46304(s, p); }
u32 f_00a46514(St_00a46514* s, char* p) { fn_00a4163c(s, p); fn_00a4163c(s, p + 4); fn_00a4163c(s, p + 8); fn_00a4163c(s, p + 12); fn_00a4163c(s, p + 16); fn_00a4163c(s, p + 20); fn_00a41278(s, p + 24, 72); u32 r = 0; u32 e = stub_00a4635c(s, p + 96); r = e; if (e == 0) { fn_00a4163c(s, p + 112); e = stub_00a46304(s, p + 116); r = e; if (e == 0) { fn_00a41278(s, p + 124, 32); fn_00a4163c(s, p + 156); } } return r; }
// as ._Z10f_00a46514P11St_00a46514Pc 00a46514
