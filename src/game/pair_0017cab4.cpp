#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
static inline bool nob(bool b) { if (b) return false; return true; }
static inline bool nob2(bool b) { return b ? false : true; }
static inline int noi(bool b) { if (b) return 0; return 1; }
extern "C" { static u8 __attribute__((noinline)) stub_0017b760(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static void __attribute__((noinline)) stub_0017b7ac(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } extern "C" void fn_000ad0a4(void*); struct S { char p[1052]; void* q; char r[184]; u64 a : 63, b : 1; }; extern "C" int fn_0017cab4(S* s) { if (!s->q || !stub_0017b760(s)) return 0; stub_0017b7ac(s); fn_000ad0a4(s->q); s->b = 1; return 1; }
