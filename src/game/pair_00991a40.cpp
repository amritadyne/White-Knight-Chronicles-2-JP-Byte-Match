#include "wkc2.h"
struct E { u32 z; u32 a; int b; u32 y; u32 f; }; extern "C" u32 fn_00bc8a80(void*, u32); extern "C" static E* __attribute__((noinline)) stub_0099185c() { E* r; __asm__ volatile ("" : "=r"(r) : ); return r; }

extern "C" {
extern "C" u32 fn_00991a40(void* s, void* a, int b, int c) { E* e = stub_0099185c(); if (!e || !a || !b) return (u32)(false); e->a = fn_00bc8a80(a, (u32)(-1)); e->b = b; if (c == -1) e->f |= 4; e->f |= 1; return (u32)(true); }
}
