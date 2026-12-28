#include "wkc2.h"
static char pad_0094f6f8[8]; extern "C" void* stub_pad_0094f6f8() { return pad_0094f6f8; } extern "C" u32 fn_00bc93c0();
extern "C" {
extern "C" u32* fn_0094f6f8() { static u32 v[8] = {1, 2, 3, 4, fn_00bc93c0(), 5}; return v; }
}
