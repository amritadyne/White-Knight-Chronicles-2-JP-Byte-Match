#include "wkc2.h"
struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };
static inline char* el(const Tm* t, int i) { char* c = (char*)t + i; c += t->m_16; return c; }
int f(Tm* t, u32 id) { int n = t->m_50; u32* p = (u32*)((char*)t + t->m_64 + t->m_16); u16 i; for (i = 0; i != n; i++) if (p[i] == id) return i; return i; }
// as ._Z1fP2Tmj 00b60a50
