#include "wkc2.h"
extern "C" static u32 __attribute__((noinline)) stub_000781a0(char p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_0007820c(const char* s) { u32 n = stub_000781a0(s[0]); if (n > 1 && s[1] == 0) return 1; if (n > 2 && s[2] == 0) return 2; if (n > 3 && s[3] == 0) return 3; return n; }
}
