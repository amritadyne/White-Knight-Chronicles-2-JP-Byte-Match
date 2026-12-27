#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0004ddf0(void* p0, void* p1, void* p2, float p3, float p4, float p5, float p6) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6)); } } 
extern "C" void fn_0004de8c(void* a, void* b, void* c, u32 k) { stub_0004ddf0(a, b, c, (k >> 24) / 255.0f, ((k >> 16) & 255) / 255.0f, ((k >> 8) & 255) / 255.0f, (k & 255) / 255.0f); }
