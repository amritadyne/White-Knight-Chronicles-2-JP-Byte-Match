#include "wkc2.h"
struct E { char p[144]; u8 a : 3, f : 1, b : 4; u8 F() { return f; }  };extern "C" { static E* __attribute__((noinline)) stub_003c6e98(void* p0, u16 p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" E* fn_003c82b4(void* s, u32 n) { if (n < 50) { u16 c = 0; for (int i = 0; i < 50; i++) { E* e = stub_003c6e98(s, i); if (e->F()) { if ((int)n == c++) return e; } } } return 0; }
