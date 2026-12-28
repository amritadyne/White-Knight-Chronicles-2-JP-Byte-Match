#include "wkc2.h"
extern "C" static bool __attribute__((noinline)) stub_0055d8ec(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static bool __attribute__((noinline)) stub_005594e0(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static bool __attribute__((noinline)) stub_00556918(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static bool __attribute__((noinline)) stub_00556974(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0055d9ec(void* s, u32 k) { switch (k) { case 1480288438u: case 3213051313u: case 3364123943u: case 792483872u: return stub_00556918(s); case 1505451543u: return stub_0055d8ec(s) && !stub_005594e0(s); case 860770231u: return stub_00556974(s); default: return 1; } }
}
