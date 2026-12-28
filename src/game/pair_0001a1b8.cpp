#include "wkc2.h"
struct Q { u8 a, b, c, d, e, f, g, h; int n; }; extern "C" static void* __attribute__((noinline)) stub_000194e4(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static Q* __attribute__((noinline)) stub_00019bd0(void* p0, int p1) { Q* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_0001a1b8(void* s, int a, int b) { if (b == 255) b = 0; void* p = stub_000194e4(s, a); if (!p) return 2; Q* q = stub_00019bd0(p, b); if (!q) return 2; if (!q->a) return q->d ? 2 : 3; if (!q->c) return 0; if (!q->f || q->n > 0) return 1; return q->e ? 0 : 3; }
}
