#include "wkc2.h"
extern "C" extern "C" { static void __attribute__((noinline)) stub_002abd18(u64 p0) { __asm__ volatile ("" : : "r"(p0)); } } extern "C" int fn_00bc2ee0(u64, u64, u32); extern "C" void fn_002ac054(u64 s, u64 d) { fn_00bc2ee0(s + 160, d, 152); stub_002abd18(s); }
