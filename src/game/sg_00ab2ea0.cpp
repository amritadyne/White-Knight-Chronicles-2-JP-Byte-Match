#include "wkc2.h"
typedef unsigned long long u64; struct Rq_00ab2ea0 { u64 a, b; char* m_16; char* m_20; int m_24, m_28; int m_32, m_36; }; extern "C" { void fn_00aabf70(int, int, Rq_00ab2ea0*); }
extern "C" { static int __attribute__((noinline)) stub_00ab18e4(void*, int*, int*, char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } } static inline void zr(u64* p) { p[4] = 0; p[0] = 0; p[1] = 0; p[3] = 0; p[2] = 0; } struct R8_00ab2ea0 { u64 q[5]; }; static inline void z8(R8_00ab2ea0* p) { p->q[0] = p->q[1] = p->q[2] = p->q[3] = p->q[4] = 0; }
static inline void rq(int h, char* b, char* o, int n) { Rq_00ab2ea0 q; zr((u64*)&q); q.m_16 = b; q.m_20 = o; q.m_32 = n; fn_00aabf70(h, 2, &q); }
void f_00ab2ea0(void* p, char* o, int n) { int a, h; Rq_00ab2ea0 q; char b[512]; o[0] = 0; if (stub_00ab18e4(p, &a, &h, b) >= 0) { zr((u64*)&q); q.m_16 = b; q.m_20 = o; q.m_32 = n; fn_00aabf70(h, 2, &q); } }
// as ._Z10f_00ab2ea0PvPci 00ab2ea0
