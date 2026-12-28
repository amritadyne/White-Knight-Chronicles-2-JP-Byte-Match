#include "wkc2.h"
struct E { int id; int t; char p[480]; u8 n; }; extern "C" static E* __attribute__((noinline)) stub_003f9d04(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static E* __attribute__((noinline)) stub_003f9d84(void* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_003fb270(void* p0, E* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static int __attribute__((noinline)) stub_004015ec(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_00401750(void* s, int id, void* k) { E* e = stub_003f9d04(s, id); if (!e) { e = stub_003f9d84(s); if (!e) return; } stub_003fb270(s, e, k); e->id = id; e->t = stub_004015ec(s, id); e->n++; }
}
