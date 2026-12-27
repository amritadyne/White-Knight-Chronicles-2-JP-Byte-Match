#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Ns : Nd { int z[3]; int m_24; }; struct Gn { int a; Nd m_4; int z16[12]; struct E48 { char z[148]; }* m_64; int m_68; }; extern Gn g_01534ab0_; typedef __builtin_va_list va_list; extern "C" int fn_01056944(char*, const char*, va_list);
static int __attribute__((noinline)) stub_00a7dc24(int, const char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int* p) { int n = 0; for (Ns* s = nxt<Ns>(&g_01534ab0_.m_4); s; s = nxt<Ns>(s)) { if (p) *p++ = s->m_24; n++; } return n; }
// as ._Z1fPi 00a7d23c
