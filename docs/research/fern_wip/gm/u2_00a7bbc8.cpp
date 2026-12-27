#include "wkc2.h"
struct Bk { int z[12]; int m_48; void* m_52; int m_56; void* m_60; };
static int __attribute__((noinline)) stub_00a7bb04(void*, int, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Bk* b, const char* n, int lim) { if (n[0] == 'm' && n[1] == '.') return stub_00a7bb04(b->m_52, b->m_48, n + 2); if (n[0] == 'c' && n[1] >= '0' && n[1] <= '7' && n[2] == '.') {  int r = stub_00a7bb04(b->m_60, b->m_56, n + 3); if (r < 0) { bad: return -1; } int k = n[1] - 48; if (k >= lim) goto bad; return r + (k * b->m_56 + b->m_48); } int r = stub_00a7bb04(b->m_52, b->m_48, n); if (r >= 0) return r; r = stub_00a7bb04(b->m_60, b->m_56, n); if (r < 0) return r; return r + b->m_48; }
// as ._Z1fP2BkPKci 00a7bbc8
