#include "wkc2.h"
typedef unsigned long long u64; struct Rq_00ab1fd0 { u64 a; u32 b0; char* m_12; char* m_16; char* m_20; int m_24, m_28; int m_32; bool m_36, m_37; }; static inline void zr(u64* p) { p[4] = 0; p[1] = 0; p[2] = 0; p[0] = 0; p[3] = 0; }
extern "C" { u32 fn_00aaa6c8(); }
extern "C" { static int __attribute__((noinline)) stub_00ab18e4(void*, int*, int*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" int fn_00ab0ecc(int, int, int, int, Rq_00ab1fd0*);
extern "C" char* strcpy(char*, const char*); extern "C" void* memset(void*, int, unsigned long);
extern "C" { static int __attribute__((noinline)) stub_00ab1c5c(char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00ab1fd0(void* p, char* o) { int h, a; Rq_00ab1fd0 t; char b[512]; char* c = b; __builtin_strcpy(b, ""); char k[544]; int r = stub_00ab18e4(p, &a, &h, c); if (r < 0) return r; if (stub_00ab1c5c(c, k) >= 0) return -201; Rq_00ab1fd0* q = &t; zr((u64*)q); t.m_12 = o; t.m_16 = b; t.m_36 = 1; t.m_37 = 0; return fn_00ab0ecc(h, a, 1, 10, q); }
// as ._Z10f_00ab1fd0PvPc 00ab1fd0
