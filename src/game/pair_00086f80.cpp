#include "wkc2.h"
static const u32 padc_00086f80[18] = {1, 2, 3, 4}; extern "C" const void* stub_padc_00086f80() { return padc_00086f80; } extern "C" { void fn_00bc2f30(void*, int, u32); }extern "C" static void __attribute__((noinline)) stub_00086e74(u32 p0, char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_00086f80(u32* a) { char b[256] = ""; stub_00086e74((u32)a, b); }
}
