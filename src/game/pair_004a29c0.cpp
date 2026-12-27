#include "wkc2.h"
#include "wkc2.h"
struct E { u32 a; int n; };
extern "C" { static E* __attribute__((noinline)) stub_0049e068(void* p0, void* p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static E* __attribute__((noinline)) stub_0049e0a0(void* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_004a29c0(void* s, u32 a, int b) { E* e = stub_0049e068(s, (void*)a); if (!e) { e = stub_0049e0a0(s); if (!e) return 0; } e->a = a; if (b) e->n++; else if (!e->n) e->n = 1; return 1; }
