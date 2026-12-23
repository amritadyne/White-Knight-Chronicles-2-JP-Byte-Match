extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00563c90(void* p0, void* p1, u16 p2) { stub_any(); }
struct X { X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); char p[32]; };
extern "C" X fn_00563dcc(void* t, u16 k) { X x; stub_00563c90(t, &x, k); return x; }
// as .fn_00563dcc 00563dcc
