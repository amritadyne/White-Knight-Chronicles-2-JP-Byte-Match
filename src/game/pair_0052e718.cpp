#include "wkc2.h"
#include "wkc2.h"
struct G { char z[16]; char t[256]; }; extern G g_014fe638; extern "C" void fn_00bc3660(char*, const char*);
extern "C" void __attribute__((noinline)) stub_0052e684() { asm volatile(""); }
extern "C" u8 __attribute__((noinline)) stub_0052e4fc() { u8 r; asm volatile("" : "=r"(r)); return r; }
extern "C" int fn_0052e718(int f, const char* n) { char* d = (char*)((u32)&g_014fe638 + 16); __builtin_strcpy(d, "/app_home/"); fn_00bc3660(d, n); stub_0052e684(); if (f) return stub_0052e4fc(); return 1; }
