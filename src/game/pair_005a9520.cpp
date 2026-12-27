#include "wkc2.h"
struct V { float a[6]; float b[6]; };extern "C" { static u8 __attribute__((noinline)) stub_005a8c00(void* p0, float p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_005a9520(void* s, u8* o, V* v, void* q) { if (!q) q = s; for (int i = 0; i < 6; i++) o[i] = stub_005a8c00(q, v->a[i] + v->b[i]); }
