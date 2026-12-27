#include "wkc2.h"
extern "C" struct P2 { u32 a, b; };extern "C" { static bool __attribute__((noinline)) stub_009807a0(void* p0, u32 p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }  extern "C" bool fn_009807dc(void* s, P2 p) { return stub_009807a0(s, p.a); }
