#include "wkc2.h"
struct R { bool f:1; u64 r:63; }; extern "C" int fn_00041b4c(void*); extern "C" static R* __attribute__((noinline,pure)) stub_0019fd14(u32 p0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u8 __attribute__((noinline,pure)) stub_001a3ee0(R* p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_001a4134(void* s, u32 a, u32 b) { R* r = stub_0019fd14(b); R* q = r; if (q->f != 0) return 0; if (stub_001a3ee0(r, fn_00041b4c(s))) return 1; q->f = 1; return 0; }
}
