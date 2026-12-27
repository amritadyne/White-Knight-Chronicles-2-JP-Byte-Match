#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_009a52c0(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" struct E { int a; int on; int c, d; }; struct P { E e[256]; }; extern "C" E* fn_009a52f0(P* p) { E* e = p->e; for (int i = 0; i < 256; i++, e++) { if (!e->on) { stub_009a52c0(e); return e; } } return 0; }
