#include "wkc2.h"
#include "wkc2.h"
extern "C" int fn_003ac5c4(void*, int);
extern "C" { static u16 __attribute__((noinline)) stub_003fa870(void* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_003fa8b8(void* p0, u16 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void* __attribute__((noinline)) stub_003fbb30(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_003fbbe4(void* s) { u16 n = stub_003fa870(s); u16 c = 0; for (u16 i = 0; i != n; i++) { void* p = stub_003fbb30(s, (void*)stub_003fa8b8(s, i)); if (p) { if (fn_003ac5c4(p, 0)) c++; } } return c; }
