#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" { static int __attribute__((noinline)) stub_0012785c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static void __attribute__((noinline)) stub_001293b4(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }extern "C" { int fn_01057bc8(void*, void (*)(), void*, u32*); int fn_01057b08(u32, void (*)(), void*); void fn_0012abb4(); } struct S { char p[88]; char m[4992]; u32 h; }; extern "C" int fn_001293f0(S* s) { if (stub_0012785c(s)) return 0; if (s->h) stub_001293b4(s); if (fn_01057bc8(s->m, fn_0012abb4, s, &s->h)) return 0; return !id(fn_01057b08(s->h, fn_0012abb4, s) != 0); }
