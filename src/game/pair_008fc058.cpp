#include "wkc2.h"
struct X { u32 z; u32 b; }; struct L1 { X* a; X* t[2]; u16 n; X* at(u16 i) { return i ? t[i - 1] : a; } }; extern "C" void fn_00bcb810(void*, void*, L1*); extern "C" static void* __attribute__((noinline)) stub_008f5bbc(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void* __attribute__((noinline,pure)) stub_008f5648(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32* fn_008fc058(void* s, u16 i) { L1 l; void* a = stub_008f5bbc(s); l.a = 0; l.t[0] = 0; l.t[1] = 0; l.n = 0; fn_00bcb810(a, stub_008f5648(s), &l); if (!l.n) return 0; if (i == 0) return &l.a->b; return &l.t[i - 1]->b; }
}
