#include "wkc2.h"
struct Y { char p[60]; int k; char q[56]; u32 f; void sf(u32 m) { f |= m; } void sf(int m, bool b) { if (b) f |= m; else f &= ~m; } }; extern "C" static void* __attribute__((noinline)) stub_0004c184(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static Y* __attribute__((noinline)) stub_0004bc20(void* p0, u32 p1) { Y* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_00048a58(void* p0, void* p1, u32 p2, u32 p3, u8 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }

extern "C" {
void fn_0004c58c(void* s, int a, u32 id, u32 m, bool on, int w) { void* x = stub_0004c184(s, a); if (!x) return; Y* y = stub_0004bc20(x, id); if (!y) return; if (w) { y->sf(m, on); } stub_00048a58(s, x, y->k, m, on); }
}
