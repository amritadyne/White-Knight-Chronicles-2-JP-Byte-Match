#include "wkc2.h"
struct AG { u32 a, b; }; extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); }
struct E36 { int k0, k4, k8; u16 k12[12]; }; struct H { char p[44]; int k44; E36 e[1]; }; struct F8 { u64 w; };
extern "C" static H* __attribute__((noinline)) stub_0019fd0c(void* p0) { H* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static F8* __attribute__((noinline)) stub_0019fd14(void* p0) { F8* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
struct R { char p[20]; float f20; };
extern "C" static R* __attribute__((noinline)) stub_001a751c(int p0, int p1, void* p2) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" int fn_001a7be4(AG* a, int n, void* w) { H* h = stub_0019fd0c(w); if (n <= 1) return 0; if ((u32)(stub_0019fd14(w)->w >> 63)) return 0; int x = fn_00041b4c(&a[0]); if (h->k44 <= x) return 0; E36* p = &h->e[x]; for (int i = 0, k = 1; k < n; k++) { int id = p->k12[i / 2]; float f = fn_00041b94(&a[k]); R* r = stub_001a751c(id, i++ + p->k0, w); R* r2 = stub_001a751c(id, i++ + p->k0, w); if (!r || !r2) return 0; r->f20 = f; r2->f20 = f; if (p->k4 < i) break; } return 1; }
