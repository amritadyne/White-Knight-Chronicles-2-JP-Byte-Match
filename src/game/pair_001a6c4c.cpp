#include "wkc2.h"
struct P { bool f:1; u64 v:63; }; extern "C" static P* __attribute__((noinline,pure)) stub_0019fd14(int p0) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static bool __attribute__((noinline)) stub_001a0828(P* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_001a6728(P* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_001a6c4c(void* s, int a, int b) { P* p = stub_0019fd14(b); if (p->f) return 0; if (!stub_001a0828(p)) { p->f = 1; return 0; } stub_001a6728(p); return 1; }
}
