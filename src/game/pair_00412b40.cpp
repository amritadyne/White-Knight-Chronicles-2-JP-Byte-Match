#include "wkc2.h"
struct E { bool on; char p[43]; int a; float t; bool f; }; extern "C" static E* __attribute__((noinline)) stub_004129fc(int p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_00412b40(int a, int b, int c, float t, bool k) { E* e = stub_004129fc(a, b); if (e && (k || e->on)) { e->on = true; e->a = c; e->t = t; e->f = true; } }
}
