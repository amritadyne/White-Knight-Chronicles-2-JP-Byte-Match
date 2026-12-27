#include "wkc2.h"
#include "wkc2.h"
extern const int g_011b4e50[];
extern "C" { static u32 __attribute__((noinline)) stub_003ff768(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_003fc0f4(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_003ff818(void* s) { u32 i = stub_003ff768(s); if (i) { int j; if (i > 14) j = 14; else j = i - 1; stub_003fc0f4(s, g_011b4e50[j]); } }
