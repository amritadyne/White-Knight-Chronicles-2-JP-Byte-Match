#include "wkc2.h"
extern "C" static u32* __attribute__((noinline,pure)) stub_004132c4(void* p0, int p1) { u32* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_0041af2c(void* s) { u32* p = stub_004132c4(s, 0); int i = 0; while (i < 512 && *p++) i++; return i; }
}
