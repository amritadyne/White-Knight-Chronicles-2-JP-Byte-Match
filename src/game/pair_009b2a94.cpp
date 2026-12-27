#include "wkc2.h"
struct L { char z[60]; u32 k; char z1[1840]; }; extern "C" { static u8 __attribute__((noinline)) stub_009b288c(void* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_009b2a94(void* s, u32* o) { L l; if (stub_009b288c(s, &l)) { *o = l.k; return 1; } return 0; }
