#include "wkc2.h"
struct Fc;
static void __attribute__((noinline)) stub_00ac7a50(char*, const char*, int) { __asm__ volatile ("" : : : "memory"); }
static bool __attribute__((noinline)) stub_00ab8688(Fc*, const char*, s64, s64) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u8 f(Fc* p, const char* s, s64 x, s64 y) { char b[256]; stub_00ac7a50(b, s, 256); return stub_00ab8688(p, b, x, y); }
// as ._Z1fP2FcPKcxx 00ab8848
