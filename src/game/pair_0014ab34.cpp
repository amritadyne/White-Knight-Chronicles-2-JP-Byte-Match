#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_0014aaa8(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct S { u32 k; int z; void* a; int n; void *b, *c; int m; void* d; }; extern "C" int fn_0014ab34(S* s) { if (s->k > 2) return !id(s->k != 9); if (s->k != 0) return 1; if (!stub_0014aaa8(s->a)) return 0; if (s->n <= 0) return 0; if (!stub_0014aaa8(s->b)) return 0; if (!stub_0014aaa8(s->c)) return 0; if (s->m <= 0) return 0; return NO(stub_0014aaa8(s->d) == 0); }
