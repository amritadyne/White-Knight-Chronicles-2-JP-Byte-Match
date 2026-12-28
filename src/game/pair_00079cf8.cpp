#include "wkc2.h"
extern "C" static int __attribute__((noinline)) stub_00078a30(const char* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_00079b74(char* p0, const char* p1, void* p2, void* p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" { char* fn_00bc3200(char*, const char*); int fn_00bc3120(char*, const char*, ...); }
extern "C" {
extern "C" int fn_00079cf8(char* o, const char* s, void* a, void* b, const char* p, bool m) { int n = stub_00078a30(s); int r = stub_00079b74(o, s, a, b); if (n <= r) return r; if (m == 0) fn_00bc3200(o, p); else stub_00079b74(o + fn_00bc3120(o, p), s, a, b); return r + stub_00078a30(p); }
}
