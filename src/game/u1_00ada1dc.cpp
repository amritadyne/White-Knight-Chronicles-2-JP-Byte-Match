extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
int f_00ada1dc(u32 x) { return ((x & 3) == 2 ? 1 : 0) | ((x & 3) == 3 ? 2 : 0) | ((x & 8) ? 64 : 0) | ((x & 16) ? 512 : 0) | ((x & 4) ? 1024 : (x & 2048) ? 4096 : 0); }
// as ._Z10f_00ada1dcj 00ada1dc
