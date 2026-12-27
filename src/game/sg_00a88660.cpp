#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00a88558() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a935d8(float);
int f_00a88660(int w) { int r; while ((r = stub_00a88558()) != 0) { if (!w) break; fn_00a935d8(0.0001f); } return r; }
// as ._Z10f_00a88660i 00a88660
