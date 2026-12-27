#include "wkc2.h"
typedef __builtin_va_list va_list_; extern "C" { void fn_01056944(char*, const char*, va_list_);  }
extern "C" { static int __attribute__((noinline)) stub_00a95f74(const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00a965e8(const char* s, ...) { char b[256]; va_list_ v; __builtin_va_start(v, s); fn_01056944(b, s, v); return stub_00a95f74(b); }
// as ._Z10f_00a965e8PKcz 00a965e8
