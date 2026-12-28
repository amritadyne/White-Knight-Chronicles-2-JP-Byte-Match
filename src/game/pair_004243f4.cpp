#include "wkc2.h"
extern "C" static bool __attribute__((noinline)) stub_004241e8(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u16* __attribute__((noinline)) stub_0042411c(void* p0) { u16* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_004243f4(void* s) { if (stub_004241e8(s)) return 4; switch (*stub_0042411c(s) >> 12) { case 1: return 1; case 2: return 6; case 3: return 4; case 4: return 2; } return 15; }
}
