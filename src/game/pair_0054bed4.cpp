#include "wkc2.h"
#include "wkc2.h"
struct E { u16 a : 4; u16 b : 4; u16 c : 8; u16 d; };
extern "C" int __attribute__((noinline)) stub_0054becc() { int r; asm volatile("" : "=r"(r)); return r; }
extern "C" { static E* __attribute__((noinline)) stub_0054beb4(u32 p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_0054bed4(u32 a, u8 b, u32 c) { int n = stub_0054becc(); for (int i = 0; i != n; i++) { E* e = stub_0054beb4(i); if (e->a == a && b == e->b && e->d == c) return 1; } return 0; }
