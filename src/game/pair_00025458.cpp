#include "wkc2.h"
#include "wkc2.h"
struct E { char z[124]; int k; }; struct B5 { int z[2]; u32 f; }; struct G5 { char z[88]; int n; }; extern G5 g_01414198;
extern "C" { static void* __attribute__((noinline)) stub_000194e4(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static E* __attribute__((noinline)) stub_00019bd0(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static B5* __attribute__((noinline)) stub_00018a2c(void* p0, u32 p1) { B5* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00025384(void* p0, int p1, int p2, int p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" void fn_00025458(void* s) { void* h = stub_000194e4(s, 8); if (!h) return; for (int i = 0; i < g_01414198.n; i++) { E* e = stub_00019bd0(h, i); if (e) { B5* b = stub_00018a2c(s, e->k); if (!b || !(b->f & 16)) stub_00025384(s, 8, i, 1, 0); } } }
