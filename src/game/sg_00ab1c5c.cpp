#include "wkc2.h"
typedef unsigned long long u64; struct Rq_00ab1c5c { u64 a, b; char* m_16; char* m_20; int m_24, m_28; int m_32; u8 m_36, m_37; }; static inline void zr(u64* p) { p[2] = 0; p[4] = 0; p[0] = 0; p[1] = 0; p[3] = 0; }
extern "C" { u32 fn_00aaa6c8(); }
extern "C" { static int __attribute__((noinline)) stub_00ab18e4(void*, int*, int*, char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" int fn_00ab0ecc(int, int, int, int, Rq_00ab1c5c*);
extern "C" char* strcpy(char*, const char*); extern "C" void* memset(void*, int, unsigned long);
int f_00ab1c5c(void* p, char* o) { int a, h; Rq_00ab1c5c t; char b[512]; __builtin_strcpy(b, ""); int r = stub_00ab18e4(p, &a, &h, b); if (r >= 0) { Rq_00ab1c5c* q = &t; zr((u64*)q); q->m_16 = b; q->m_20 = o; q->m_32 = 544; q->m_36 = !(fn_00aaa6c8() & 0x20000); q->m_37 = 0; r = fn_00ab0ecc(h, a, 1, 8, q); } return r; }
// as ._Z10f_00ab1c5cPvPc 00ab1c5c
