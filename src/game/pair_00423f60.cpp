#include "wkc2.h"
struct R { char p[14]; u16 a, b; }; extern "C" static R* __attribute__((noinline)) stub_00423ef4(void* p0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
 extern "C" float fn_005a3bc0(float, float); inline float mx(float a, float b) { if (a > b) { float t = a; a = b; b = t; } if (a == 0.0f) return b; if (b == 0.0f) return a; return fn_005a3bc0(a, b); }
extern "C" {
extern "C" float fn_00423f60(void* s) { float a = (float)stub_00423ef4(s)->a / 100.0f; float b = (float)stub_00423ef4(s)->b / 100.0f; if (a == 0.0f && b == 0.0f) return 1.0f; if (a > b) { float t = a; a = b; b = t; } if (a == 0.0f) return b; if (b == 0.0f) return a; return fn_005a3bc0(a, b); }
}
