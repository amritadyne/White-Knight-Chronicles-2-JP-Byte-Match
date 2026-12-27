#include "wkc2.h"
struct K { void* a[3]; }; struct S { int a; K* k; };
extern "C" { static bool __attribute__((noinline)) stub_003fc808(S* a0, void* a1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static bool __attribute__((noinline)) stub_003fa198(S* a0, void* a1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static u16 __attribute__((noinline)) stub_003fa250(S* a0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_003ffa90(S* a0, void* a1, int a2, int a3, int a4) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4)); } }
extern "C" int fn_00400034(S* s, void* p) { if (!stub_003fc808(s, p)) return 0; if (stub_003fa198(s, p)) return 0; if (stub_003fa250(s) == 3) return 0; u32 i; for (i = 0; i < 3; i++) if (!s->k->a[i]) { s->k->a[i] = p; break; } stub_003ffa90(s, p, 0, 0, 0); return 1; }
