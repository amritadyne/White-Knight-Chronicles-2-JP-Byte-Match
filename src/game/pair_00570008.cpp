#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_0056ffd0(void* p0, void* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_00570008(void* s, u8* o, int n) { for (u32 i = 0; i != n; i++) { if (i == 64) break; *o++ = stub_0056ffd0(s, (void*)i); } }
