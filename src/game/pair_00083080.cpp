#include "wkc2.h"
 struct TP; struct TP; extern "C" { static void* __attribute__((noinline)) stub_00082bdc(int p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } TP* fn_00083080(int a0, int a1) { TP* t0; t0 = (TP*)stub_00082bdc((int)(a1)); if ((int)(t0) == 0) { return (TP*)(0); } if ((u32)a0 != FIELD(u32, t0, 8)) { return (TP*)(0); } return (TP*)(t0); } } 
