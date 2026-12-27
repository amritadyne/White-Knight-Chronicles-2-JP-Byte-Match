#include "wkc2.h"
struct Fc; struct Pr { s64 a, b; };
extern "C" { static void __attribute__((noinline)) stub_00ac7a50(char* a, const char* b, int c) { __asm__ volatile ("" : : : "memory"); } static bool __attribute__((noinline)) stub_00ab8688(Fc* p, const char* s, Pr q) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
bool f(Fc* p, const char* s, Pr q) { char b[256]; stub_00ac7a50(b, s, 256); return stub_00ab8688(p, b, q); }
// as ._Z1fP2FcPKc2Pr 00ab8848
