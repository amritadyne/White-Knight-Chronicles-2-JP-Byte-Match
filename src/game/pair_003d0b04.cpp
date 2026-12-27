#include "wkc2.h"
#include "wkc2.h"
extern "C" { u32 fn_000769b4(void*, const char*, int, int, int, int); extern char g_011aff30[]; }
static char pad_003d0b04[8]; extern "C" { static char* __attribute__((used)) stub_anchor_003d0b04() { return pad_003d0b04; } }
static inline u32 hs(const char* s) { return fn_000769b4(g_011aff30, s, 0, -1, 0, 0); } struct S;
extern "C" { static void __attribute__((noinline)) stub_003cc2f4(S* p0, u32 p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_003d0b04(S* s) { static u32 k[] = { hs("bk1003"), hs("bk1004"), hs("bk1013"), hs("bk1017"), hs("bk1034"), hs("bk1040"), hs("bk1068"), hs("bk1073"), 0 }; for (u32* p = k; *p; p++) stub_003cc2f4(s, *p, 0); }
