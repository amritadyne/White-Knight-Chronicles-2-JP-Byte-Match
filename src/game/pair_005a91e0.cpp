#include "wkc2.h"
struct S { char p[140]; float k; }; struct O { u32 z; float a, b; u32 y; float c, d, e, f; u32 w[4]; float g; }; struct F5 { u32 z[4]; float f[5]; }; extern "C" static float __attribute__((noinline)) stub_005a8ce8(void* p0, void* p1, void* p2, void* p3, int p4) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static float __attribute__((noinline)) stub_005a8d00(void* p0, void* p1, void* p2, void* p3, int p4) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static float __attribute__((noinline)) stub_005a8d64(void* p0, void* p1, void* p2, int p3) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" static float __attribute__((noinline)) stub_005a8d74(void* p0, void* p1, void* p2, int p3) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

extern "C" {
extern "C" void fn_005a91e0(S* s, O* o, char* p, char* q, F5* r) { int k = 0; int i; for (i = 0; i < 5; i++) { if (r->f[i] > 0.0f) break; } if (i != 5) k = i; o->a = stub_005a8ce8(s, p + 220, q + 256, r, 3); o->b = stub_005a8d00(s, p + 220, q + 256, r, k); o->c = stub_005a8d64(s, p + 220, q + 256, 3); o->d = stub_005a8d74(s, p + 220, q + 256, k); o->e = stub_005a8d64(s, p + 220, q + 292, 3); o->f = stub_005a8d74(s, p + 220, q + 292, k); o->g = ((o->a + o->b) - (o->c + o->d + o->e + o->f)) * s->k; }
}
