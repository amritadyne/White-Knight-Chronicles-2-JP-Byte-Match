#include "wkc2.h"
// The allocator tag's constructor, K::K(int) (used by the pool_*.cpp files).
extern "C" {
static void __attribute__((noinline)) stub_0002b478(int p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
void fn_0002b48c(int a0, int a1) {
    stub_0002b478(a0, a1);
}
}
