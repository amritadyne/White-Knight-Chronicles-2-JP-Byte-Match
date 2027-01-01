#include "wkc2.h"
extern "C" { static const char g_011b4de8[88] = {1}; static const char* __attribute__((used)) stub_anchor_003eb2a4() { return g_011b4de8; } }
static const u8 ta[] = {3, 4, 5, 6, 7, 2, 0};extern "C" { static int __attribute__((noinline)) stub_003eb298(void* p0, int p1, u8 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } 
extern "C" int fn_003eb2a4(void* s) { int n = 0; for (const u8* p = ta; *p; p++) n += stub_003eb298(s, 130, *p); return n; }
