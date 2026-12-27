#include "wkc2.h"
#include "wkc2.h"
struct S; struct O; struct P { u8 a0, a1, a2, a3, a4, a5; char z[2]; int i8; int i12; };
extern "C" { static O* __attribute__((noinline)) stub_000194e4(S* p0, int p1) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static P* __attribute__((noinline)) stub_00019bd0(O* p0, int p1) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00025384(S* p0, int p1, int p2, int p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" void fn_0002555c(S* s) { for (int i = 0; i < 11; i++) { if (i == 2 || i == 4 || i == 1 || i == 3 || i == 5) { if (stub_00019bd0(stub_000194e4(s, i), 0)->a0) stub_00025384(s, i, 0, 0, 0); } } }
