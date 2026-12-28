#include "wkc2.h"
extern "C" static u8 __attribute__((noinline)) stub_002e3140(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u8 __attribute__((noinline)) stub_002e2f74(void* p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u8 __attribute__((noinline)) stub_002efc24(void* p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_002efd5c(void* s, int a, int b) { u8 r;  if (a) r = stub_002e3140(s); else r = stub_002e2f74(s, b); if (!r) return 0; return stub_002efc24(s, 1);  }
}
