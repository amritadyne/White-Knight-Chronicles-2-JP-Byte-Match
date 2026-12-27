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
extern "C" { static u16 __attribute__((noinline)) stub_0059a36c(void* p0, u32 p1) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } extern "C" { static s64 __attribute__((noinline)) stub_0059a34c(void* p0) { s64 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct T { u8 k; char p[21]; u16 a[4]; }; struct S { T* t; }; extern "C" void fn_005a1990(S* s, void* k) { T* t = s->t; if (t->k != 0) return; u16* p = t->a; for (u32 i = 0; i < (u32)stub_0059a34c(k); i++) *p++ = stub_0059a36c(k, i); }
