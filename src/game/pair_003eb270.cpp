#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_003eaf54(void* p0, u8 p1, u8 p2, u8 p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } } static char pad_003eb270[61];
extern "C" { static char* __attribute__((used)) stub_anchor_003eb270() { return pad_003eb270; } }
struct E { u8 a, b, c; };
static E es[8];
extern "C" void fn_003eb270(void* a, int i) { stub_003eaf54(a, es[i].a, es[i].b, es[i].c, 0); }
