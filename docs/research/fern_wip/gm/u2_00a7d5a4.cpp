#include "wkc2.h"
struct En { int z[5]; }; struct Bk { int z[12]; int m_48; En* m_52; int m_56; En* m_60; }; extern "C" Bk* fn_00a7b77c(int, const char*);
static int __attribute__((noinline)) stub_00a7bbc8(Bk*, const char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a7d34c(En*, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int k, const char* n, const char* p, int* oi, int* op) { Bk* b = fn_00a7b77c(k, 0); if (b) { int i = stub_00a7bbc8(b, n, 0); if (i >= 0) { En* e = i < b->m_48 ? &b->m_52[i] : &b->m_60[(i - b->m_48) % b->m_56]; int v = stub_00a7d34c(e, p); if (oi) *oi = i; if (op) *op = v; return 1; } } return 0; }
// as ._Z1fiPKcS0_PiS1_ 00a7d5a4
