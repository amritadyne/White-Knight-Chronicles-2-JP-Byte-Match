#include "wkc2.h"
extern "C" float fn_005a2b20(float); extern "C" static short __attribute__((noinline, pure)) stub_00431684(void* p0, int p1) { short r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_00432f20(void* s, int a, int b) { int k = stub_00431684(s, 0); float f = fn_005a2b20((float)stub_00431684(s, 1)); float g = fn_005a2b20((float)stub_00431684(s, 2)); return (int)((float)k + f * (float)a + g * (float)b); }
}
