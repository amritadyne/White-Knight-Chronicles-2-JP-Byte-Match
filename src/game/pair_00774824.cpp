#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_007740e0(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_00774768(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct S { char p[96920]; bool a; u8 b; }; extern "C" int fn_00774824(S* s) { if (!stub_007740e0(s)) return 0; if (!stub_00774768(s)) return 0; if (!s->a) return 0; return NO(s->b == 0); }
