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
extern "C" { static u16 __attribute__((noinline)) stub_00559934(void* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static int __attribute__((noinline)) stub_0055885c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static int __attribute__((noinline)) stub_00558894(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" void fn_00562b3c(void*, void*, void*, int); struct S { void* o; }; struct Msg { int z; u16 id; char p[14]; int a, b, c, d[4]; }; struct Rs { int a, b; };static inline void send(S* s, Msg* m) { Rs r; fn_00562b3c(&r, s->o, m, 1); } extern "C" void fn_0055b7a4(S* s, int v, int w) { if (stub_00558894(s) == v && stub_0055885c(s) == w) return; Msg m; m.id = 8; m.a = stub_00559934(s); m.b = v; m.c = w; send(s, &m); }
