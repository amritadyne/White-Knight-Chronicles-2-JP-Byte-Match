#include "wkc2.h"
struct E { u32 id, v; }; extern "C" static int __attribute__((noinline)) stub_0055dad4(void* p0, E* p1, u32 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_0055dd08(void* s) { E l[204]; int n = stub_0055dad4(s, l, 0xffffffffu); for (u32 i = 0; i < n; i++) if (l[i].id == 0xff996de5u || l[i].id == 0x7f8b0d1eu || l[i].id == 0x889e5d73u || l[i].id == 0x4dbd6f9cu || l[i].id == 0x59bb5e17u) return 0; return 1; }
}
