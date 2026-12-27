#include "wkc2.h"
extern "C" struct S { u64 x; }; extern "C" u32 fn_0006a4e8(S* s) { return (u32)((s->x + 0x100000 - 1) >> 20); }
