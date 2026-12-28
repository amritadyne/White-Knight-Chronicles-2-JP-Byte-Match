#include "wkc2.h"
struct S1b { char p[264]; void* a264; void* a; void* b; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" extern Gb* g_00401fe0_0; extern "C" void* fn_003a21a4(void*, void*); extern "C" static bool __attribute__((noinline)) stub_003fc934(void* p0, void* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static bool __attribute__((noinline)) stub_003ffa90(void* p0, void* p1, int p2, int p3, int p4) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static void __attribute__((noinline)) stub_003ff8b4(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" int fn_00401fe0(void* s, void* k) { void* m = g_00401fe0_0->o->s->a; if (!m) return 0; if (!stub_003fc934(s, k)) { stub_003ff8b4(s, k); return 0; } bool r; if (fn_003a21a4(m, k)) r = stub_003ffa90(s, k, 1, 1, 0); else { r = stub_003ffa90(s, k, 1, 0, 0); if (!r) r = stub_003ffa90(s, k, 0, 0, 1); else r = 1; } return r; }
}
