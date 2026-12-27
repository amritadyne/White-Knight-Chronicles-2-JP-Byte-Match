#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" extern "C" { static u8* __attribute__((noinline)) stub_00427324(void* p0, u32 p1) { u8* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }extern "C" int fn_0042737c(void* a, u32 k, void* p, int n) { if (!p) return 0; if (k == 527086760u) return ((u8*)(n + (int)stub_00427324(a, 1304260508u)))[0] != 0; return NO(stub_00427324(a, 1304260508u)[n] != 0); }
