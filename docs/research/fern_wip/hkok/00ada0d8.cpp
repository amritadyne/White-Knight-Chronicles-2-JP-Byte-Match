extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
int f(u32 a, u32 c, u8 b) { return (b == true) ? 0x80010713 : 0x80010702; }
// as ._Z1fjjh 00ada0d8
