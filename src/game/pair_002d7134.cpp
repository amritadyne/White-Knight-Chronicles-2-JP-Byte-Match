#include "wkc2.h"
extern "C" struct S { int z; u64* q; }; extern "C" void fn_002d7134(S* s, u64 i) { u32 k = i >> 6; s->q[k] &= ~(1ULL << (i - k * 64)); }
