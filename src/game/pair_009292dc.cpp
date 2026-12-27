#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00929054(void* p0, int p1, int p2, void* p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" struct L { union { u64 q; struct { int a, b; }; }; int c; }; extern "C" void fn_009292dc(void* o, int k, int a, int b, int c) { L l; l.q = 0; l.c = c; l.a = a; l.b = b; stub_00929054(o, k, 3, &l, 1); }
