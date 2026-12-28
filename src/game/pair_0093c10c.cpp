#include "wkc2.h"
extern "C" static bool __attribute__((noinline)) stub_0093c0a8(void* p0, void* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_0093c10c(void* a, void* b, void* c, void* d) { return stub_0093c0a8(a, c) && stub_0093c0a8(b, d) || stub_0093c0a8(a, d) && stub_0093c0a8(b, c); }
}
