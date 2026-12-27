#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00570088(void* p0, void* p1, u8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } 
extern "C" void fn_005700c8(void* s, const u8* o, int n) { for (int i = 0; i != n && __builtin_expect(i != 64, 1); i++) stub_00570088(s, (void*)i, o[i]); }
