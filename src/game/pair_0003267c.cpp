#include "wkc2.h"
#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_000325bc(S* p0, const char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static int __attribute__((noinline)) stub_00030b10(S* p0, void* p1, int p2, bool p3, int p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_0002f99c(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_0002f988(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" int fn_0003267c(S* s, const char* n, u32 f, void* p, int k) { stub_000325bc(s, n); int r = stub_00030b10(s, p, k, ~f & 1, 0); if (r == 0) { if (f & 16) stub_0002f99c(s, 1); else stub_0002f99c(s, 0); if (f & 256) stub_0002f988(s, 1); else stub_0002f988(s, 0); } return r; }
