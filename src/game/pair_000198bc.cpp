#include "wkc2.h"
struct E { int z[2]; int v; };extern "C" { static E* __attribute__((noinline)) stub_000197e4(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" { static E* __attribute__((noinline)) stub_0001983c(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void* fn_000198bc(void* a, int b) { E* e = (E*)stub_000197e4(a, b); if (__builtin_expect(!e, 0)) { e = (E*)stub_0001983c(a, b); if (!e) return 0; } return &e->v; }
