#include "wkc2.h"
extern "C" static int* __attribute__((noinline)) stub_004132c4(int p0, int p1) { int* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_004132ec(int a, int b) { int* p = (int*)stub_004132c4(a, 0); for (int i = 0; i < 512; i++, p++) { if (p[0] == 0) return i; if (b != 0 && p[0] == b) return -2; } return -1; }
}
