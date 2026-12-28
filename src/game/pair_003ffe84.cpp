#include "wkc2.h"
struct T { char p[28]; void* a[24]; }; struct S { u32 z; T* t; }; extern "C" static bool __attribute__((noinline)) stub_003fbf60(S* p0, void* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static bool __attribute__((noinline)) stub_003fa198(S* p0, void* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u16 __attribute__((noinline)) stub_003fa2a0(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_003ffa90(S* p0, void* p1, int p2, int p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }

extern "C" {
extern "C" int fn_003ffe84(S* s, void* a) { if (!stub_003fbf60(s, a)) return 0; if (stub_003fa198(s, a)) return 0; if (stub_003fa2a0(s) == 24) return 0; for (int i = 0; i < 24; i++) if (!s->t->a[i]) { s->t->a[i] = a; break; } stub_003ffa90(s, a, 1, 0, 0); return 1; }
}
