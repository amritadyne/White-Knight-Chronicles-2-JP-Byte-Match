#include "wkc2.h"
static void* __attribute__((noinline)) stub_00a492c4(void*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a49304(void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void* f() { void* r = stub_00a492c4(0); if (stub_00a49304(r) == 0) return 0; return r; }
// as ._Z1fv 00a4957c
