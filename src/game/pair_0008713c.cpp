#include "wkc2.h"
struct F { int t; int z; char* p; char c; }; extern "C" int fn_0007c388(char*, int); extern "C" static char* __attribute__((noinline)) stub_00086cdc(void* p0) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_00086fd4(char* p0, char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_0008713c(void* s, F* f) { if (!f) return; if (f->t == 9) { char* b = stub_00086cdc(s); stub_00086fd4(b, b); char* p = b + fn_0007c388(b, 1); while (f->p > p) *p++ = 32; } *f->p = f->c; }
}
