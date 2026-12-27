#include "wkc2.h"
extern "C" { static void* __attribute__((noinline)) stub_00a492c4(void*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a49304(void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void* f_00a4957c(void* p) { void* r = stub_00a492c4(p); return stub_00a49304(r) ? r : 0; }
// as ._Z10f_00a4957cPv 00a4957c
