#include "wkc2.h"
struct S; extern "C" { static int __attribute__((noinline)) stub_00556a88(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static int __attribute__((noinline)) stub_0055a44c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" u32 fn_0055a498(S* s) { u32 r = 0; int n = stub_00556a88(s); for (int i = 0; i != n; i++) if (stub_0055a44c(s, (void*)i)) r++; return r; }
