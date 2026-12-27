#include "wkc2.h"
extern "C" static int __attribute__((noinline)) stub_003a6694(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } struct E { char p[5076]; }; struct M { char p[49152]; E e[20]; }; struct A { char p[8]; M* m; }; extern "C" int fn_003a6850(A* a) { for (int i = 0; i < 20; i++) stub_003a6694(a, &a->m->e[i]); return 1; }
