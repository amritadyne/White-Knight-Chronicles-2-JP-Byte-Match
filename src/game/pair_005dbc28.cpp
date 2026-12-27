#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" static char* __attribute__((noinline)) stub_005dbb80(void* p0) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }extern int g_011aff30; extern "C" u32 fn_000769b4(void*, const char*, int, int, int, int); extern "C" int fn_005dbc28(void* s, u32 k) { const char* n = stub_005dbb80(s); if (!n) return 0; return !id(fn_000769b4(&g_011aff30, n + 64, 0, -1, 0, 0) != k); }
