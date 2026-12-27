#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct R { char p[8]; u32 f; }; struct L { u32 a; u16 b, c; u32 d; u32 e; u8 t; u8 x[3]; } __attribute__((aligned(16))); extern "C" { static R* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_000faf54(void* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }struct T { u16 a; int b; }; struct Q { char p[23228]; u32 f; }; struct S { char p[856012]; Q* q; }; extern "C" int fn_000fbf48(S* s, T* t) { if (!t || stub_000f9420(s, 14)) return 0; L l; l.t = 14; l.a = t->b; l.b = t->a; l.c = s->q->f & 2 ? 0 : 3; return NO(stub_000faf54(s, &l) == 0); }
