extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00563c90(void* p0, void* p1, u16 p2) { stub_any(); }
struct X_00563dcc { X_00563dcc() __asm__("fn_00556538"); ~X_00563dcc() __asm__("fn_00556554"); char p[32]; };
extern "C" X_00563dcc fn_00563dcc(void* t, u16 k) { X_00563dcc x; stub_00563c90(t, &x, k); return x; }
// as .fn_00563dcc 00563dcc
