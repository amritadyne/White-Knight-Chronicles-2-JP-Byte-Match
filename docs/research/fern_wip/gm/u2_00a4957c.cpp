#include "wkc2.h"
static void* __attribute__((noinline)) stub_00a492c4(void*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a49304(void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void* f(void* p) { void* r = stub_00a492c4(p); return stub_00a49304(r) ? r : 0; }
// as ._Z1fPv 00a4957c
