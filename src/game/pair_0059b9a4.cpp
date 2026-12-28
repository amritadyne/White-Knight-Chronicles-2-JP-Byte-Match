#include "wkc2.h"
extern "C" static int __attribute__((noinline, pure)) stub_0059ac14(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_0059accc(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_0059b9a4(void* s, short k) { k = (short)k; s64 v = stub_0059ac14(s) + (int)k; v = v < 0 ? 0 : v; v = v > 0xffffffffLL ? 0xffffffffLL : v; stub_0059accc(s, (u32)v); }
}
