// flags: -O2
#include "wkc2.h"
typedef unsigned long long u64; struct Rq { u64 a; u32 b0; char* m_12; char* m_16; char* m_20; int m_24, m_28; int m_32; u8 m_36, m_37; }; static inline void zr(u64* p) { p[0] = 0; p[1] = 0; p[2] = 0; p[3] = 0; p[4] = 0; }
extern "C" { u32 fn_00aaa6c8(); }
static int __attribute__((noinline)) stub_00ab18e4(void*, int*, int*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" int fn_00ab0ecc(int, int, int, int, Rq*);
extern "C" char* strcpy(char*, const char*); extern "C" void* memset(void*, int, unsigned long);
static int __attribute__((noinline)) stub_00ab1c5c(char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Kk { char z[528]; int m_528; char y[12]; };
int f(void* p, char* o) { int h, a; Rq t; char b[512]; char* c = b; __builtin_strcpy(b, ""); Kk k; int r = stub_00ab18e4(p, &a, &h, c); if (r < 0) return r; if (stub_00ab1c5c(c, (char*)&k) == -2) return -2; Rq* q = &t; u32 h__ = (u32)q; zr((u64*)((Rq*)h__)); t.m_12 = o; t.m_16 = b; t.m_36 = 1; t.m_37 = 0; if (k.m_528 & 1) return fn_00ab0ecc(h, a, 1, 11, ((Rq*)h__)); if (k.m_528 & 2) return fn_00ab0ecc(h, a, 1, 13, ((Rq*)h__)); return -1; }
// as ._Z1fPvPc 00ab1d34
