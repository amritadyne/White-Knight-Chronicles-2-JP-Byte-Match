#include "wkc2.h"
#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_00425324(void* p0, s8* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" u8 fn_00425578(void* s, s8* o) { s8 t[9]; __builtin_memset(o, 0, 9); u8 r = stub_00425324(s, t); for (int i = 0; i < 9; i++) { if (t[i] < 0) t[i] = 0; o[i] = t[i]; } return r; }
