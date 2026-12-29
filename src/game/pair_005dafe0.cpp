#include "wkc2.h"
extern "C" static bool __attribute__((noinline)) stub_005daba0(void* p0, float p1, float p2, float p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "f"(p1), "f"(p2), "f"(p3)); return r; }
extern "C" static bool __attribute__((noinline)) stub_005dabd0(void* p0, float p1, float p2, float p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "f"(p1), "f"(p2), "f"(p3)); return r; }
extern "C" static bool __attribute__((noinline)) stub_005dac00(void* p0, float p1, float p2, float p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "f"(p1), "f"(p2), "f"(p3)); return r; }

extern "C" {
#include "wkc2_ppu.h"
int fn_005dafe0(void* s, vector float a, vector float b, vector float c) { if (!stub_005daba0(s, vec_extract(a, 0), vec_extract(b, 0), vec_extract(c, 0))) return 0; if (!stub_005dabd0(s, vec_extract(a, 1), vec_extract(b, 1), vec_extract(c, 1))) return 0; if (!stub_005dac00(s, vec_extract(a, 2), vec_extract(b, 2), vec_extract(c, 2))) return 0; return 1; } }