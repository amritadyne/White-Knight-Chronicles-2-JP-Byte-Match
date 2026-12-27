#include "wkc2.h"
struct En_00a7d5a4 { int z[5]; }; struct Bk_00a7d5a4 { int z[12]; int m_48; En_00a7d5a4* m_52; int m_56; En_00a7d5a4* m_60; }; extern "C" { static Bk_00a7d5a4* __attribute__((noinline)) stub_00a7b77c(int, const char*) { Bk_00a7d5a4* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a7bbc8(Bk_00a7d5a4*, const char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a7d34c(En_00a7d5a4*, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00a7d5a4(int k, const char* n, const char* p, int* oi, int* op) { Bk_00a7d5a4* b = stub_00a7b77c(k, 0); if (b) { int i = stub_00a7bbc8(b, n, 0); if (i >= 0) { En_00a7d5a4* e = i < b->m_48 ? &b->m_52[i] : &b->m_60[(i - b->m_48) % b->m_56]; int v = stub_00a7d34c(e, p); if (oi) *oi = i; if (op) *op = v; return 1; } } return 0; }
// as ._Z10f_00a7d5a4iPKcS0_PiS1_ 00a7d5a4
