// flags: -O2
#include "wkc2.h"
struct Rq { s64 m_0; int m_8, m_12; char* m_16; char* m_20; s64 m_24; int m_32; u8 m_36, m_37; }; extern "C" { int fn_00ab0ecc(int, int, int, int, Rq*); int fn_00ab1c5c(const void*, char*); }
static int __attribute__((noinline)) stub_00ab18e4(const char*, int*, int*, char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00ab1d34(const char*, int) { __asm__ volatile ("" : : : "memory"); }
int f(const char* a, const char* b, int m) { u32 h__ = (u32)b; int d0, d1; char p1[512]; char p0[512]; char st[540]; p0[0] = 0; p1[0] = 0; int r = stub_00ab18e4(a, &d1, &d0, p0); if (r < 0) return r; r = stub_00ab18e4(((const char*)h__), &d1, &d0, p1); if (r < 0) return r; if (fn_00ab1c5c(a, st) == -2) return -2; if (fn_00ab1c5c(((const char*)h__), st) >= 0) { if (!(m & 1)) return -201; stub_00ab1d34(((const char*)h__), 1); } Rq q; __builtin_memset(&q, 0, 40); q.m_36 = 1; q.m_12 = m; q.m_16 = p0; q.m_20 = p1; q.m_37 = 0; return fn_00ab0ecc(d0, d1, 1, 12, &q); }
// as ._Z1fPKcS0_i 00ab1e44
