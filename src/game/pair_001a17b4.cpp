#include "wkc2.h"
struct AG { u32 a, b; }; extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); }
struct E36 { int k0, k4, k8; u16 k12[12]; }; struct H { char p[44]; int k44; E36 e[1]; }; struct F8 { u64 w; };
extern "C" static H* __attribute__((noinline)) stub_0019fd0c(void* p0) { H* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static F8* __attribute__((noinline)) stub_0019fd14(void* p0) { F8* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_001a0430(int p0, int p1, float p2, void* p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
extern "C" int fn_001a17b4(AG* a, int n, void* w) { H* h = stub_0019fd0c(w); if (n <= 4) return 0; if ((u32)(stub_0019fd14(w)->w >> 63)) return 0; int c = fn_00041b4c(&a[0]); int x = fn_00041b4c(&a[1]); int y = fn_00041b4c(&a[2]); if (x >= h->k44 || y >= h->k44) return 0; E36* p = &h->e[x]; E36* q = &h->e[y]; AG* g = a + 3; for (int i = 0; i < c; i++) { int u = fn_00041b4c(g++); int v = fn_00041b4c(g++); if (p->k8 <= u) return 0; if (q->k8 <= v) return 0; stub_001a0430(p->k0 + u * 2 + 1, q->k0 + v * 2, 0.5f, w); } return 1; }
