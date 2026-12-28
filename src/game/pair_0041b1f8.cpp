#include "wkc2.h"
struct E { bool on, b; char z[2]; void* v; char q[36]; u32 a; float t; bool f; }; extern "C" static E* __attribute__((noinline)) stub_0041af7c(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static bool __attribute__((noinline)) stub_0041b050(void* p0, int p1, void* p2) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_0041b1f8(void* s, int k, void* v) { E* e = stub_0041af7c(s, k); if (e) { e->a = 0; e->t = 0; e->v = v; e->b = false; e->on = true; e->f = true; return 1; } return stub_0041b050(s, k, v); }
}
