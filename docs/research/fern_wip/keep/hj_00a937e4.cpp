#include "wkc2.h"
struct Wv { char z[8]; u32 m_8; u32 m_12; };
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static Wv* __attribute__((noinline)) stub_00a9360c(void*) { Wv* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(void* p) { Wv* w = stub_00a9360c(p); if (w) return le(w->m_12) & 0x7fffffff; return -1; }
// as ._Z1fPv 00a937e4
