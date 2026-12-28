#include "wkc2.h"
extern "C" struct S { char p[9]; u8 a : 2; u8 b : 1; u8 c : 5; }; extern "C" static int __attribute__((noinline)) stub_00826dd0(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } extern "C" { int fn_00826e84(S* s) { switch (*((u8*)s + 9) & ~0x20) { case 1: return (*((u8*)s + 9) & 0x20) ? 89 : 15; case 2: return stub_00826dd0(s); } return 1; } } 
