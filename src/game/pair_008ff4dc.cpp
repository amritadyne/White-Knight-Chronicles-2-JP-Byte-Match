#include "wkc2.h"
extern "C" { static void* __attribute__((noinline)) stub_008ff31c(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct G { char p[24]; void* a; void* b; }; extern G g_008ff4dc_0; extern "C" void* fn_008ff4dc(void* s, int k) { return stub_008ff31c(s, k ? g_008ff4dc_0.a : g_008ff4dc_0.b); }
