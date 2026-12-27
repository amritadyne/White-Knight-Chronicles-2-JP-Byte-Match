#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_0079a92c(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_0079a99c(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_0079a9e0(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct S { char p[96432]; bool a; u8 b; }; extern "C" int fn_0079aa9c(S* s) { if (!stub_0079a92c(s)) return 0; if (!stub_0079a99c(s)) return 0; if (!stub_0079a9e0(s)) return 0; if (!s->a) return 0; return NO(s->b == 0); }
