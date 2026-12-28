#include "wkc2.h"
struct C { u32 a, b; u16 x, y, w, h; }; extern "C" void fn_00bc8380(void*, void*, C); extern "C" static int __attribute__((noinline, pure)) stub_00827138(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_008271f8(short p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_00827308(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_00827330(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00828b88(void* s, void* a, int b, int c) { int k = stub_008271f8(stub_00827138(c)); int x = stub_00827308(k); int y = stub_00827330(k); C t; u16 k_ = 32; t.a = b; t.y = y; t.w = k_; t.x = x; t.b = 0; t.h = k_; fn_00bc8380(s, a, t); }
}
