#include "wkc2.h"
extern "C" u8 fn_005c8f8c(void*, u8); extern "C" { static void* __attribute__((noinline)) stub_0055327c(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" u32 fn_005536fc(void* s) { u32 r = 0; void* p = stub_0055327c(s); if (p) { for (int i = 1; i <= 12; i++) if (fn_005c8f8c(p, i)) r |= 1 << i; } return r; }
