#include "wkc2.h"
extern "C" struct Q4 { float x, y, z, w; }; extern "C" { static void* __attribute__((noinline)) stub_0096d058(void* s, void* t, Q4 p) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(t), "f"(p.x)); return r; } } extern "C" void* fn_0096d0a0(void* s, void* t, float x, float y, float z, float w) { Q4 q; q.x = x; q.y = y; q.z = z; q.w = w; return stub_0096d058(s, t, q); }
