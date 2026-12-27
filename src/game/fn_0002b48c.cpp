#include "wkc2.h"
// The allocator handle's constructor, K(tag): a call to the shared constructor.
struct K { u32 a, b, c; K(int tag); };
extern "C" { void wkc2_may_throw(void); static __attribute__((noinline)) void stub_0002b478(K* k, int tag) { wkc2_may_throw(); __asm__ volatile("" : : "r"(k), "r"(tag)); } }
K::K(int tag) { stub_0002b478(this, tag); }
