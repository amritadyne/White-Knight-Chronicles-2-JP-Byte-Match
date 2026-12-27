#include "wkc2.h"
extern "C" { static u16 __attribute__((noinline)) stub_00313120(void* p0, void* p1, void* p2, void* p3, void* p4) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; } } 
extern "C" u16 fn_00313210(void* a, void* b, void* c, float x, float y) { float p[11], q[11]; for (int i = 0; i < 11; i++) { p[i] = x; q[i] = y; } return stub_00313120(a, b, c, p, q); }
