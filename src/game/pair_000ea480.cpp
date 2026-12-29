#include "wkc2.h"
struct S { void** k0; u32 k4; void* k8; u32 k12; u32 k16; u32 k20[1]; };
extern "C" static int __attribute__((noinline)) stub_000ea020(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void* __attribute__((noinline)) stub_000ea390(u32 p0, u32 p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static void __attribute__((noinline)) stub_000e9f08(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_000ea240(void* p0, u32 p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" int fn_000ea480(S* s, u32 z, u32 n, u32 al) { int r = stub_000ea020(s->k20); if (r < 0) return r; s->k12 = z * n; s->k8 = stub_000ea390(al, s->k12, 0); if (__builtin_expect(!s->k8, 0)) { stub_000e9f08(s->k20); return -1; } s->k16 = n; s->k0 = (void**)stub_000ea390(16, n * 4, 0); if (__builtin_expect(!s->k0, 0)) { stub_000ea240(s->k8, n * 4, 0); s->k8 = 0; stub_000e9f08(s->k20); return -1; } char* p = (char*)s->k8; for (u32 i = 0; i < n; i++) { s->k0[i] = p; p += z; } s->k4 = n; return 0; }
