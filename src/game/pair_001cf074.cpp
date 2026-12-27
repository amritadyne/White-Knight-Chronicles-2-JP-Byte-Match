#include "wkc2.h"
extern "C" { static u32* __attribute__((noinline)) stub_001cf00c(void* p0) { u32* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct S;
extern "C" void fn_001cf074(S* s, u8 c) { u32* p = stub_001cf00c(s); if (!p) return; for (int i = 0; i < 5; i++, p++) *p = (*p & 0xffffff00) + c; }
