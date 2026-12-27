#include "wkc2.h"
static inline bool id(bool b) { return b; }
static inline int no(bool b) { return b ? 0 : 1; }
#define NO(x) (id(x) ? 0 : 1)
extern "C" struct R { char p[8]; u32 f; }; struct L { u32 a; u16 b, c; u32 d; u32 e; u8 t; u8 x[3]; } __attribute__((aligned(16))); extern "C" { static R* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_000faf54(void* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }extern "C" int fn_000fb1a0(void* s, u32 v) { R* r = stub_000f9420(s, 33); if (r) { r->f |= v; return 1; } L l; __builtin_memset(&l, 0, 20); l.t = 33; l.d = v; return NO(stub_000faf54(s, &l) == 0); }
