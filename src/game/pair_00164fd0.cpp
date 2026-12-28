#include "wkc2.h"
static char pad_00164fd0[8]; extern "C" void* stub_pad_00164fd0() { return pad_00164fd0; } extern "C" { u32 fn_00bc37b0(const char*); }
extern "C" {
extern "C" u32 fn_00164fd0() { static u32 h = fn_00bc37b0("sharetex.p3img"); return h; }
}
