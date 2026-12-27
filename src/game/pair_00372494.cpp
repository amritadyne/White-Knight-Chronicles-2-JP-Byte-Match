#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc2f30(void*, int, u32); u32 fn_00bc2f00(const char*); int fn_01059a48(const char*, u32*, char*, u32*); }
extern "C" { static void __attribute__((noinline)) stub_00372024(void* p0, u16 p1, char* p2, void* p3, u8 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" void fn_00372494(void* a, u16 b, const char* s, void* c, u8 d) { char t[2048]; u32 n, m; if (s) { fn_00bc2f30(t, 0, 2048); n = fn_00bc2f00(s) + 1; m = 2048; fn_01059a48(s, &n, t, &m); t[2047] = 0; stub_00372024(a, b, t, c, d); } }
