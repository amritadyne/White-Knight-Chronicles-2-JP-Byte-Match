#include "wkc2.h"
extern "C" struct P2 { int a, b; }; extern "C" { static void* __attribute__((noinline)) stub_00526ac4(void* s, P2 p) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(p.a)); return r; } } extern "C" void* fn_00526b10(void* s, int a, int b) { P2 p; p.a = a; p.b = b; return stub_00526ac4(s, p); }
