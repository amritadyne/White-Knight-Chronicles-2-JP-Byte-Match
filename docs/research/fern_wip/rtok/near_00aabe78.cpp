#include "wkc2.h"
struct Rx { int a, m_4; }; extern const char* g_0135498c_[]; extern "C" { Rx* fn_00aabb8c(u32, const char*); int fn_00ab0f9c(int, const char*); }
static Rx* __attribute__((noinline)) stub_00aabb8c(int, const char*) { Rx* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(int a, int v) { const char* s = g_0135498c_[0]; Rx* r = fn_00aabb8c(a, s); if (r && fn_00ab0f9c(v, s) >= 0) r->m_4 = v; }
// as ._Z1fii 00aabe78
