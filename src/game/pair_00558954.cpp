#include "wkc2.h"
template <class T> inline const T& mxx(const T& a, const T& b) { return a < b ? b : a; } template <class T> inline const T& mnn(const T& a, const T& b) { return b < a ? b : a; } extern "C" static int __attribute__((noinline)) stub_00558894(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_00558688(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" inline float z0() { volatile float z; *(u32*)&z = 0; return z; } float fn_00558954(void* s) { int a = stub_00558894(s); int b = stub_00558688(s); float f = (float)a / (float)b; if (f > 1.0f) f = 1.0f; else if (f < (float)0) f = 0; return f; }
}
