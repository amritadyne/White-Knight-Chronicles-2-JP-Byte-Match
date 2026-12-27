#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_0001d83c(void* p0, int p1, u8 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" void fn_0001d958(char* a, u8 k) { for (int i = 0; i != 14336; i += 112) { if (*(u8*)(a + i + 5778)) { u32 f = *(u32*)(a + i + 5752); if ((f & 1) && !(f & 0x2000000)) stub_0001d83c(a, *(int*)(a + i + 5748), k); } } }
