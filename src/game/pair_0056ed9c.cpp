#include "wkc2.h"
struct E { char p[268]; }; struct S { E e[40]; }; extern "C" static void __attribute__((noinline)) stub_0056ebbc(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0056ec0c(S* p0, E* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_0056ed9c(S* s, int k) {  stub_0056ebbc(s, k); for (s64 i = 0; i < 40; i++) stub_0056ec0c(s, &s->e[i], k);  }
}
