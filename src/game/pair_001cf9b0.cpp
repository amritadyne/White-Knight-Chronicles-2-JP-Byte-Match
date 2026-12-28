#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_001cf884(void* p0, void* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_001cf9b0(void* s, void* a, vec v) { struct C { u8 b[4]; } ; u32 l = -1; for (int i = 0; i < 4; i++) ((u8*)&l)[i] = (int)((float*)&v)[i]; stub_001cf884(s, a, l); }
}
