#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_009625a8(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_009641d8(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_009631bc(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static void __attribute__((noinline)) stub_00962534(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }struct S { char p[80]; void* a; char q[46]; s16 n; u8 b; char r[63]; int k; }; extern "C" int fn_00964450(S* s, u8 b, s16 n) { if (!s->a) return 0; if (n <= 0) return 0; if (s->k > 0) stub_00962534(s); s->b = b; s->n = n; if (!stub_009625a8(s)) return 0; if (!stub_009641d8(s)) return 0; return NO(stub_009631bc(s) == 0); }

